# BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF

## Resumen

Gemma 4 26B-A4B-it QB-RoleMix GGUF es una cuantizacion de precision mixta del modelo google/gemma-4-26B-A4B-it, publicada por el usuario BaireDon mediante su propio motor de cuantizacion denominado QuantBase. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun la nomenclatura A4B. Esta version GGUF esta pensada para inferencia en llama.cpp y reduce el peso de descarga a 15,39 GB, frente a los 50,51 GB del modelo original en BF16.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion no uniforme que, segun los datos del autor, mejora de forma notable la fidelidad respecto a una cuantizacion Q4 uniforme: reduce la divergencia KL de 0,1782 a 0,0420 y mantiene el 93,1% de acuerdo en top-1 frente al 85,3% de Q4 uniforme. Ademas, conserva todos los prompts de IFEval que superaba el modelo original (42/42), mientras que Q4 uniforme perdia tres (39/42). Es un ejemplo practico de cuantizacion consciente de roles de tensor para modelos MoE.

El modelo esta orientado a generacion de texto conversacional, con soporte declarado de ingles y coreano, y licencia Apache 2.0 segun la model card, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que conviene verificar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del repositorio |
| Parametros totales | 25.233.142.046 (metadatos del Hub, ~26B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B, no confirmado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4 con precision mixta (QB-RoleMix); un unico archivo Q4 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo gemma-4-26B-A4B-it-QB-RoleMix-Q4.gguf, 15,39 GB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es, segun los metadatos, un transformer de tipo Mixture of Experts con 25.233.142.046 parametros totales. La nomenclatura A4B indica que se activan aproximadamente 4.000 millones de parametros por token, aunque la model card de esta cuantizacion no detalla la configuracion de expertos, el numero de capas ni la dimension oculta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion QB-RoleMix, implementado con el motor QuantBase del autor. En lugar de aplicar una cuantizacion Q4 uniforme a todos los tensores, asigna precisiones diferenciadas segun el rol de cada tensor dentro de la arquitectura MoE. Segun los datos del autor, el archivo final es 0,89 GB mas pequeno que un Q4 uniforme y reduce la divergencia KL de 0,1782 a 0,0420 en la build de evaluacion. No se detalla la metodologia exacta de asignacion de precision por rol ni el algoritmo de calibracion.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo, heredados del modelo base Gemma 4 26B-A4B-it, aunque no se documentan capacidades especificas en la model card.
- Seguimiento de instrucciones: la evaluacion IFEval-50 muestra 44/50 prompts superados en modo estricto, superior al original (42/50) y a Q4 uniforme (41/50).
- Capacidad multilingue limitada a los idiomas declarados (en, ko); no se declara soporte de castellano.
- Esta build es exclusivamente de texto: no incluye proyector de vision (mmproj), por lo que no soporta entrada de imagenes.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al ocupar 15,39 GB en Q4, el modelo cabe en GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090) usando llama.cpp con offload completo de capas (`-ngl 99`), lo que permite ejecutar un MoE de 26B en hardware asequible.
- Servicio de chat en ingles o coreano con latencia controlada: al activar solo ~4B parametros por token, el coste computacional por token es menor que el de un modelo denso de 26B, adecuado para atencion al cliente o asistentes conversacionales multi-turno en esos idiomas.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para comparar Q4 uniforme frente a precision mixta por rol, con metricas publicadas de KLD, acuerdo top-k, perplejidad e IFEval.
- Prototipado de pipelines de generacion de texto en entornos sin acceso a GPU de datacenter: la build GGUF funciona con llama-server y puede integrarse en flujos de CI o herramientas internas que no requieran vision.
- Investigacion sobre fidelidad de cuantizacion en modelos MoE: los datos de IFEval (42/42 prompts originales preservados frente a 39/42 en Q4 uniforme) son utiles para estudiar como la precision mixta afecta al seguimiento de instrucciones.
- Inferencia en CPU o configuraciones hibridas CPU/GPU: el formato GGUF y el tamano de 15,39 GB permiten ejecucion parcial en CPU con llama.cpp cuando no hay VRAM suficiente para el modelo completo.

## Benchmarks y rendimiento

| Metrica | Original (BF16) | Q4 uniforme | QB-RoleMix |
|---|---:|---:|---:|
| Tamano GGUF | 50,51 GB | 16,28 GB | 15,39 GB |
| KLD de logits vs original (menor es mejor) | 0 | 0,1782 | 0,0420 |
| Acuerdo top-1 de token | 100% | 85,3% | 93,1% |
| Acuerdo top-10 | 100% | 77,8% | 89,7% |
| Cambio de perplejidad | — | +13,4% | +1,7% |
| IFEval-50 prompts superados (estricto) | 42/50 | 41/50 | 44/50 |
| IFEval-50 instrucciones superadas (estricto) | 67/76 | 66/76 | 69/76 |
| Prompts originales que siguen superandose | — | 39/42 | 42/42 |

Nota del autor: las metricas de KLD, acuerdo de tokens, perplejidad e IFEval se midieron sobre la build de evaluacion de QB-RoleMix antes de la reduccion final de 0,87 GB; la descarga usa formatos GGUF estandar. Con 50 prompts, una diferencia de uno o dos aciertos esta dentro del ruido. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,4 GB solo para los pesos en Q4, mas overhead de contexto KV; con contexto de 8192 tokens se recomienda al menos 16-18 GB de VRAM para offload completo.
- GPU recomendadas: RTX 4080 (16 GB) o RTX 4090 (24 GB) para ejecucion completa en GPU; A100 40/80 GB o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM; en tarjetas de 12 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server, segun el ejemplo de la model card con `-c 8192 -ngl 99`), y por extension cualquier runtime compatible con GGUF como Ollama o LM Studio, siempre que soporte Gemma 4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it QB-RoleMix (esta ficha) | 25,2B totales, ~4B activos | No disponible | GGUF Q4 mixto, 15,39 GB | Apache 2.0 | KLD 0,0420 vs original; IFEval 44/50 |
| Gemma 4 26B-A4B-it Q4 uniforme | 25,2B totales, ~4B activos | No disponible | GGUF Q4, 16,28 GB | Apache 2.0 | KLD 0,1782; IFEval 41/50 |
| google/gemma-4-26B-A4B-it (original BF16) | 25,2B totales, ~4B activos | No disponible | BF16, 50,51 GB | Apache 2.0 | Referencia de fidelidad; IFEval 42/50 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano: no se declara soporte de castellano ni de otros idiomas, por lo que el rendimiento fuera de esos idiomas no esta garantizado.
- Build solo de texto: no incluye proyector de vision (mmproj), por lo que no puede procesar imagenes aunque el modelo base pudiera.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion introduce una divergencia adicional respecto al original (KLD 0,0420, perplejidad +1,7%).
- Licencia: la model card declara Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar los terminos exactos antes de uso comercial.
- Requiere una build de llama.cpp que soporte Gemma 4; versiones antiguas no cargaran el modelo.
- Las metricas de evaluacion se tomaron sobre una build previa a la reduccion final de tamano de 0,87 GB, por lo que los valores pueden variar ligeramente en el archivo descargado.
- La asignacion de precision por rol de QB-RoleMix no esta documentada en detalle, lo que dificulta auditar el proceso de cuantizacion.
- Contexto maximo no documentado: no se puede asumir una ventana concreta sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/gemma-4-26B-A4B-it-QB-RoleMix-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
