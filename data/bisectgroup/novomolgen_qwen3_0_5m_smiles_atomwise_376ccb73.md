# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_376ccb73

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas representadas en notacion SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_0_5m_smiles_atomwise_376ccb73`, emplea una arquitectura derivada de Qwen3 con apenas 473.024 parametros totales y un ancho de modelo (`d_model`) de 64, lo que lo situa en la categoria de modelos extremadamente pequenos para investigacion y prototipado.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros entre modelos de distinto tamano. La model card advierte de forma critica que la lectura de logits requiere un multiplicador `logit_mult = 384 / d_model` (en este caso 6) para mantener la temperatura efectiva correcta; sin el, la generacion con `AutoModelForCausalLM` produce resultados sesgados.

Su relevancia radica en que sirve como punto de partida de bajo coste computacional para experimentos de generacion molecular, ajuste fino y validacion de pipelines quimicos, aunque su tamano tan reducido limita drasticamente la calidad y coherencia de las moleculas generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3, entrenada con muP |
| Parametros totales | 473.024 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3 (transformer decoder-only con atencion causal) a una escala minima: `d_model = 64`, con 473.024 parametros. Se ha entrenado bajo muP con ancho base `d_base = 384`, lo que implica que los logits en bruto deben multiplicarse por `384 / d_model = 6` antes de aplicar softmax. La model card insiste en cargar el modelo mediante `load_novomolgen`, que instala un hook de escalado del readout muP automaticamente; usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente produce una temperatura efectiva incorrecta.

La variante se identifica como `smiles_atomwise`, lo que sugiere un tokenizador o esquema de representacion atomo a atomo sobre cadenas SMILES, aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: cadenas SMILES que representan moleculas.
- Modelado de lenguaje autorregresivo sobre vocabulario quimico atomo a atomo.
- Punto de partida para ajuste fino (fine-tuning) en tareas de generacion molecular.
- Compatible con la libreria `transformers` y con text-generation-inference (tags de endpoints compatibles).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es exclusivamente SMILES.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de pipelines de generacion molecular: sirve para validar el flujo completo (descarga, carga con `load_novomolgen`, muestreo, validacion con RDKit) antes de escalar a checkpoints mayores de la familia NovoMolGen.
- Experimentos academicos de muP: permite estudiar la transferencia de hiperparametros entre anchos de modelo con un coste computacional minimo, gracias a su `d_model = 64`.
- Ajuste fino sobre datasets quimicos pequenos: su reducido numero de parametros (473.024) hace viable el fine-tuning en CPU o en una unica GPU consumer para tareas de generacion de scaffolds o fragmentos.
- Generacion de SMILES para aumento de datos: puede emplearse como generador rapido de cadenas candidatas que luego se filtran por validez quimica con herramientas externas.
- Pruebas de integracion de infraestructura: util como modelo de juguete para validar despliegues con `transformers`, TGI o endpoints compatibles sin consumir recursos significativos.
- Investigacion sobre tokenizacion atomwise: permite comparar esquemas de tokenizacion de SMILES frente a alternativas a nivel de caracter o de fragmento.
- Educacion y demos: ejemplo didactico de como aplicar el escalado muP en la lectura de logits en modelos de lenguaje quimicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (473.024 parametros en fp32 ocupan ~1,9 MB de pesos; el grueso del consumo proviene de activaciones y del entorno de ejecucion).
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU es suficiente; tambien A100 o H100 sin aprovechamiento practico de su capacidad.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_atomwise_376ccb73 | 473.024 | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de generacion molecular (ChemGPT, MolGPT, etc.) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Escala minima: con 473.024 parametros, la calidad y coherencia quimica de las moleculas generadas sera muy limitada; no es apto para produccion.
- Requisito critico de carga: usar `AutoModelForCausalLM` sin el hook muP produce logits con temperatura efectiva incorrecta (`logit_mult = 6` para `d_model = 64`). Es obligatorio cargar con `load_novomolgen`.
- Riesgo de alucinacion: elevado; es esperable una alta proporcion de SMILES invalidos o quimicamente inconsistentes.
- Longitud de contexto no documentada, lo que impide planificar tareas que requieran ventanas largas.
- Sesgos conocidos: no disponibles; al entrenarse sobre datos quimicos, puede reflejar sesgos de la fuente del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide verificar su procedencia y posibles restricciones subyacentes.
- Sin resultados de benchmarks publicados, no hay evidencia objetiva de rendimiento.
- Cero descargas y cero likes en el Hub en el momento de la consulta, lo que sugiere un checkpoint experimental sin validacion comunitaria.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual del analisis; conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_376ccb73
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
