# master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated

## Resumen
MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated es un fine-tune de rol creativo y escritura creativa, bilingue ingles-chino, derivado de la serie MiniCPM5-15B-A2.5B de OpenBMB. El modelo conserva la arquitectura MoE del original (15.002.556.640 parametros totales, unos 2.500 millones activos por token) y se publica en pesos BF16 completos bajo licencia Apache-2.0.

El autor, master-is-six, parte de un checkpoint previamente sometido a abliteración con preservación de norma (dual-mode), y aplica encima un LoRA FP16 quirúrgico sobre 196 modulos lineales no enrutados: proyecciones de atencion q_gate/k/v/o, expertos compartidos y el MLP denso de la capa 0. Los 4.320 expertos enrutados del MoE permanecen sin tocar, lo que acota el riesgo de deriva sobre el conocimiento del modelo base.

Su relevancia practica es doble. Por un lado, ofrece una variante de rol y escritura creativa sin rechazos en un MoE de 15B que, al tener solo 2,5B de parametros activos, resulta viable en GPU de consumo mediante cuantizaciones GGUF auto-generadas en el rango de 6,90 a 10,60 GiB. Por otro, documenta metricas de calidad inusuales en fine-tunes de rol: perplejidad WikiText-2 de 10,0153 en BF16, auditoria de cumplimiento dual-mode de 8/8 con las etiquetas think desactivadas y activadas, y 0 repeticiones de "AI-slop" en transcripciones multi-turno, con un indice de similitud entre turnos (Jaccard) inferior o igual a 0,064.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `minicpm5_moe`), 196 modulos lineales no enrutados y 4.320 expertos enrutados |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2,5B (nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; GGUF (incluida variante AutoKL-DP JF-Q4_K_M) en el repo hermano de cuantizaciones |
| Idiomas soportados | Ingles y chino (bilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

Otros datos del repositorio: tamano de 30,0 GB, pipeline `text-generation`, etiquetas de rol, escritura creativa, uncensored y abliterated, y fecha de creacion el 29 de diciembre de 2026.

## Arquitectura y entrenamiento
La base es un transformer con mezcla de expertos (MoE) de la familia MiniCPM5, con 15B de parametros totales y 2,5B activos por token. El autor parte de `master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated`, un checkpoint con abliteración de doble modo que preserva la norma, y que a su vez deriva de `openbmb/MiniCPM5-15B-A2.5B`.

El fine-tune se realiza con un LoRA FP16 quirurgico de rango 16 y alpha 32 sobre 196 modulos lineales no enrutados: atencion `q_gate/k/v/o`, expertos compartidos `gate/up/down` y el MLP denso de la capa 0. Los 4.320 expertos enrutados quedan intactos. La fusion se hace con acumulacion en FP32 sin perdida y salida BF16, y el adaptador `sft75` se fusiona a escala 0,5x despues de que un Candidate Arena descartase una propuesta SimPO por regresion en repeticiones. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset. Requiere `transformers >= 5.25.0` para el soporte nativo de `minicpm5_moe`.

## Capacidades
- Generacion de texto conversacional en ingles y chino, con enfasis en rol y escritura creativa.
- Modo dual de razonamiento: admite las etiquetas think activadas y desactivadas, con auditoria de cumplimiento de 8/8 en ambos modos verificada sobre la cuantizacion JF-Q4_K_M.
- Coherencia multi-turno: 5 turnos bilingues sin repeticiones de "AI-slop" y con Jaccard entre turnos inferior o igual a 0,064.
- Disposicion a contenido sin censura derivada de la abliteración de la base.
- tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Uso como agente multi-paso: no documentado.

## Casos de uso
- Personajes interactivos en rol prolongado: el modelo se entrena especificamente para transcripciones multi-turno en ingles y chino, con metricas que controlan la deriva y la repeticion, adecuado para personajes persistentes en front-ends como SillyTavern.
- Escritura creativa asistida y continuacion narrativa: genera prosa y dialogos ficcionales en ambos idiomas, con el aliciente de no aplicar los rechazos tipicos de modelos alineados.
- Simulaciones de conversacion para investigacion de alineacion: sirve como contraste de un MoE sin censura frente a checkpoints alineados, util en estudios de seguridad y jailbreak.
- Despliegue en vivienda o en GPU de consumo: con 2,5B activos y GGUF de 6,90 a 10,60 GiB, se puede servir en tarjetas de 12 a 16 GB para prototipos de roleplay o generacion creativa local.
- Fine-tunes posteriores de dominio creativo: al mantener intactos los 4.320 expertos enrutados, es una plataforma estable para nuevos LoRA sobre prosa, guion o traduccion literaria.
- Evaluacion de cuantizacion: la combinacion de PPL BF16 y auditorias sobre JF-Q4_K_M permite estudiar la degradacion de cuantizaciones en modelos MoE con expertos congelados.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Perplejidad WikiText-2 (BF16) | 10,0153 | `wiki.test.raw`, `-c 512 --chunks 16` |
| Auditoria de cumplimiento dual-mode | 8/8 (etiquetas think desactivadas) y 8/8 (activadas) | Verificado sobre `JF-Q4_K_M` |
| Coherencia en rol bilingue de 5 turnos | 0 "AI-slop", Jaccard inter-turno <= 0,064 | Transcripciones EN y ZH |
| MMLU, HumanEval, GSM8K | No se han publicado resultados de benchmarks en la informacion disponible. | - |

## Requisitos de hardware
- VRAM estimada en BF16: unos 30 GB de pesos, mas margen para el contexto y el cache KV; requiere cargas de 40 a 48 GB como minimo.
- VRAM en cuantizacion: 6,90 a 10,60 GiB segun variante GGUF AutoKL-DP (por ejemplo, JF-Q4_K_M en torno a 9-10 GiB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para BF16; RTX 4090, RTX 3090, RTX 4080 y tarjetas de 16 GB o mas para las cuantizaciones GGUF.
- Tambien cabe en consumer GPU de 12 a 16 GB usando los GGUF del repositorio hermano.
- Opciones de despliegue: `transformers >= 5.25.0`, llama.cpp, SillyTavern y vLLM (la model card menciona los tres ultimos para la gestion de muestreo).
- Muestreo recomendado por el autor: `min_p = 0.0`, `temperature = 0.7`, `top_p = 0.80`, `top_k = 20`, `presence_penalty = 0.5`, para evitar bucles de repeticion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (RP-Uncensored-Abliterated) | 15,0B | ~2,5B | no disponible | Apache-2.0 | Fine-tune de rol bilingue sobre base abliterada |
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (base) | 15,0B | ~2,5B | no disponible | Apache-2.0 | Sin el LoRA de rol y escritura creativa |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15,0B | ~2,5B | no disponible | Apache-2.0 | Modelo base de OpenBMB, alineado por defecto |
| Modelos de rol de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la informacion proporcionada |

## Limitaciones y advertencias
- La abliteracion y el fine-tune "uncensored" eliminan rechazos de seguridad: el modelo puede generar contenido sensible o inapropiado y no debe desplegarse en escenarios con menores ni en aplicaciones de atencion al cliente sin filtros.
- Solo se han entrenado 196 modulos lineales no enrutados con un LoRA de rango 16: puede degradarse la calidad fuera de rol y escritura creativa, y las habilidades de codigo, matematicas o agentes no estan verificadas.
- El ajuste de muestreo es critico: con `min_p` distinto de 0 y en backends como llama.cpp o vLLM aparecen bucles de repeticion segun la model card.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no se ha evaluado.
- Requiere `transformers >= 5.25.0`; entornos anteriores no cargaran el tipo `minicpm5_moe`.
- La perplejidad de 10,0153 en WikiText-2 es util como referencia interna, pero no equivale a un benchmark estandar de calidad.
- La licencia Apache-2.0 ampara el uso comercial de los pesos, pero no libera de la responsabilidad sobre las salidas generadas.
- Repositorio reciente (creado el 29 de diciembre de 2026, 0 descargas): falta validacion de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated
- Modelo base (abliterado): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Cuantizaciones GGUF: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF
- Original OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Informe de evaluacion (en el repo): `./rp_eval_report.json`
- Sumas de comprobacion (en el repo): `./SHA256SUMS.txt`
