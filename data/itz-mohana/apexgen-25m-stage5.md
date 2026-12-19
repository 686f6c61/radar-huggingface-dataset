# itz-mohana/apexgen-25m-stage5

## Resumen

ApexGen-25M (Stage-5) es un modelo fundacional de tipo encoder-decoder con 25.998.518 parámetros, desarrollado por Mohana Krishna Nannuru (itz-mohana), especializado en generación de novo de SMILES a partir de espectros de masas MS/MS sin catálogo de candidatos, edición molecular condicional y puntuación dual-encoder de espectros. Su rasgo diferencial es que impone estequiometría elemental y conservación de equivalentes de anillo y doble enlace (RDBE) en tiempo real en cada token SMILES generado, mediante capas `AdaRMSNorm` moduladas por un vector de presupuesto químico de 16 dimensiones.

La arquitectura combina un encoder de 6 capas con atención GQA 6:2 y sesgos de pares conscientes de química (`MassDiffSheafAttention`), un puente dual con cuatro vías de teacher dropout (`DualFoundationBridge`), y un decoder de 6 capas con atención cruzada de doble flujo. El modelo se entrenó en una única TPU v5e-1 de Colab en dos fases: preentrenamiento en JAX con `bf16` (25.000 pasos) y alineación posterior en PyTorch/XLA con SimPO, VICReg y V-REx (6.000 pasos).

Es relevante porque aborda un cuello de botella clásico de la espectrometría de masas computacional: la generación de estructuras químicas válidas y coherentes con la fórmula molecular observada sin depender de bases de datos de referencia. Su tamaño compacto (26 M de parámetros, checkpoint principal de 104 MB) permite inferencia en hardware modesto, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con GQA 6:2, QK-Norm, RoPE en decoder, SwiGLU, `AdaRMSNorm` con modulación estequiométrica y atención cruzada de doble flujo |
| Parametros totales | 25.998.518 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens genérica; el encoder admite hasta 64 picos (`max_peaks = 64`) y el decoder hasta 192 tokens SMILES (`max_smiles_len = 192`) |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `fp32`/`bf16`; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (campo `language: en`); la salida es SMILES, no texto natural |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); estado de reanudación en `.pkl`; entrenamiento original en JAX `bf16` |

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder de 6 capas por lado, con `d_model = 384` y FFN SwiGLU de `d_ff = 1.024`. La atención usa GQA con ratio 3:1 (6 cabezas de query, 2 de key/value, `d_head = 64`), QK-Norm y RoPE en el decoder. El vocabulario es de 64 tokens y el estado estequiométrico tiene 16 dimensiones (10 conteos atómicos normalizados más RDBE). Componentes destacables: `DoubleSingleMassEmbed` codifica masas exactas en `fp32` con defecto de masa centrado y 16 frecuencias armónicas multiescala; `MassDiffSheafAttention` añade sesgos de pares basados en diferencia de masa y una compuerta aprendible de iones complementarios (tolerancia 0,015 Da); `DualFoundationBridge` inyecta opcionalmente representaciones de profesores externos (CycleSheaf-MS v3 de 512d y PhysSpec-ED v2.5 de 640d más 4.263 dimensiones de fingerprint proyectadas a 16 tokens latentes), manteniendo siempre activo el flujo de picos crudos para inferencia sin profesores; y `AdaRMSNorm` modula cada capa del decoder con un vector de presupuesto químico restante, actuando como contador en vivo de átomos C, H, N, O, S, P, F, Cl, Br, I y RDBE pendientes.

El entrenamiento se realizó en dos fases sobre una TPU v5e-1 de Colab. La fase 1 (JAX `bf16`, 25.000 pasos, 1,713 pasos/s, SWA con `swa_count = 101`) usó el corpus `itz-mohana/perturbms-25m` con `cv_fold != 4`; la telemetría final reporta `ce = 0,649`, `form = 0,525`, `fp = 0,214` y `nce = 0,0058`. La fase 2 (PyTorch/XLA, 6.000 pasos) aplicó SimPO con margen Rank-1, VICReg y V-REx sobre una mezcla 70 % generación / 30 % edición, con telemetría final `ce = 0,506`, `form = 0,289`, `r1 = 0,213` y `r1_win = 0,9922`. En los runs ZDO el profesor PhysSpec se desactivó por solapamiento del 99,26 % (IK14 crudo) entre ChemBioMS-24M+ y MassSpecGym, mientras que CycleSheaf-MS v3 permaneció activo en modo `cs_only_teacher`.

## Capacidades

- Generación de novo de SMILES condicionada por espectro MS/MS, sin catálogo de candidatos.
- Edición molecular condicional (modo edición con `is_edit` y vector de delta de fórmula).
- Conservación estricta de estequiometría elemental y RDBE durante la generación token a token.
- Puntuación dual-encoder de candidatos para recuperación con fórmula emparejada, combinando log-verosimilitud normalizada por longitud con similitud coseno en esfera unitaria (factor 2,0).
- Codificación de espectros con picos de hasta 64 entradas, intensidades normalizadas por rango (invariancia de instrumento) y banderas de isótopos.
- Condicionamiento por aducto (16 embeddings) y por modo (4 embeddings).
- Soporte de teacher dropout de cuatro vías para inferencia con o sin profesores externos.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Anotación de novo en metabolómica no dirigida: dado un espectro MS/MS experimental, generar directamente estructuras candidatas SMILES sin consultar bases de datos, útil cuando el metabolito no está catalogado. La ventana de 64 picos y la conservación estequiométrica reducen la generación de estructuras químicamente imposibles.
- Reclasificación de candidatos en bibliotecas: para cada fórmula molecular observada, puntuar candidatos existentes con la función de scoring dual-encoder y reordenar resultados de búsqueda en bibliotecas como MassBank o GNPS.
- Edición molecular guiada por espectro: modificar estructuras conocidas (por ejemplo, añadir un grupo funcional o cambiar un heteroátomo) condicionando el decoder con el vector de delta de fórmula y el modo edición, útil en estudios de biotransformación y metabolismo de fármacos.
- Detección de artefactos y contaminantes: generar estructuras coherentes con espectros de fondo o ruido para distinguir señales reales de contaminantes de laboratorio en pipelines de control de calidad.
- Integración en pipelines de identificación en química analítica: el checkpoint de 104 MB cabe en GPU de consumo, por lo que puede desplegarse en estaciones de trabajo de laboratorio para anotación en tiempo real durante adquisición cromatográfica.
- Investigación en modelos fundacionales para espectrometría: el código está disponible en GitHub (`cycle-sheaf`) con scripts de entrenamiento en JAX y PyTorch/XLA, lo que permite reproducir las dos fases y adaptar el modelo a nuevos corpus MS/MS.
- Puntuación de candidatos en flujos de re-ranking: combinar la puntuación dual-encoder con motores de búsqueda por similitud espectral para mejorar el hit@1 y hit@20 en tareas de identificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las métricas objetivo (`tanimoto`, `mces`, `validity`, `exact-formula`, `hit@1`, `hit@20`) pero no incluye valores numéricos por benchmark ni comparaciones con modelos de referencia. Los únicos datos numéricos disponibles son las métricas de entrenamiento: fase 1 con `ce = 0,649`, `form = 0,525`, `fp = 0,214`, `nce = 0,0058`; fase 2 con `ce = 0,506`, `form = 0,289`, `r1 = 0,213`, `r1_win = 0,9922`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint principal pesa 104,12 MB; en `fp32` el modelo de 26 M de parámetros ocupa aproximadamente 0,1 GB de pesos, más activaciones. Una estimación razonable es inferior a 1 GB de VRAM en inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100. El entrenamiento original usó una TPU v5e-1 de Colab.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (checkpoint `.pt`); el código de referencia está en `github.com/mkrishna793/cycle-sheaf`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo específico de dominio con vocabulario SMILES de 64 tokens, esos motores genéricos no son directamente aplicables.
- Latencia y throughput estimados: no disponibles para inferencia. Durante el entrenamiento en TPU v5e-1 se registraron 1,713 pasos/s en fase 1, dato no extrapolable a inferencia en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de generación de novo de SMILES desde MS/MS (como MSNovelist, SIRIUS/CSI:FingerID o DeepMASS) no aparecen citados en la model card, por lo que no es posible establecer una comparativa con datos verificables de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ApexGen-25M Stage-5 | 25.998.518 | 64 picos / 192 tokens SMILES | Apache 2.0 | Hugging Face (`itz-mohana/apexgen-25m-stage5`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el corpus de entrenamiento (`perturbms-25m`) determina la distribución química cubierta y puede sesgar la generación hacia clases moleculares sobrerrepresentadas.
- Riesgo de alucinación: aunque la conservación estequiométrica y de RDBE reduce estructuras imposibles, el modelo puede generar SMILES válidos pero químicamente inverosímiles o no presentes en datos reales; la model card no reporta tasas de validez ni de exactitud de fórmula en evaluación independiente.
- Limitaciones de contexto e idioma: el encoder está limitado a 64 picos y el decoder a 192 tokens SMILES; espectros con más picos requieren selección o agregación previa. El campo de idioma es inglés y la salida es SMILES, no texto natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- Caveats para producción: el modelo se entrenó en una única TPU v5e-1 de Colab con 25.000 + 6.000 pasos, lo que sugiere un presupuesto de cómputo modesto; no hay benchmarks públicos de evaluación independiente; el profesor PhysSpec se desactivó en los runs ZDO por solapamiento del 99,26 % con MassSpecGym, lo que implica que los resultados en ese conjunto no son comparables con métodos que usan datos solapados; la puntuación dual-encoder requiere forzar cada candidato por el decoder, lo que añade coste por candidato en recuperación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/itz-mohana/apexgen-25m-stage5
- Dataset de entrenamiento: https://huggingface.co/datasets/itz-mohana/perturbms-25m
- Código fuente: https://github.com/mkrishna793/cycle-sheaf
- Contacto del autor: mohanakrishnanannuru@gmail.com
