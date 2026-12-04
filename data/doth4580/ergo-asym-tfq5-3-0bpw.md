# doth4580/Ergo-Asym-TFQ5-3.0bpw

## Resumen

Ergo-Asym-TFQ5-3.0bpw es una cuantizacion asimetrica y calibrada con informacion de Hessiana del modelo Amazon-FMR/Ergo-bf16, un transformer Mixture-of-Experts (MoE) de 1.105,6 mil millones de parametros totales y 56,9 mil millones de parametros activos por token. Lo desarrolla el usuario independente doth4580 sobre los pesos abiertos de Amazon, y aplica una codificacion trellis de 16 estados (L=16) en formato TFP5 v5/PWV5 v5 para comprimir los pesos de 2,2 TiB en BF16/FP32 hasta 426,4 GiB, una relacion de compresion de 5,19x.

La innovacion principal es la asignacion asimetrica de bits por subespacio segun su sensibilidad: las proyecciones up_proj de los expertos enrutados reciben 2,50 bits por peso, mientras que las down_proj reciben 3,50 bits por peso, porque las primeras estan protegidas por la no linealidad ReLU al cuadrado (que anula mas del 50% de las preactivaciones negativas) y las segundas inyectan directamente en el flujo residual. Todo el resto de componentes criticos (embeddings, lm_head, atencion GQA, routers, expertos compartidos y normas) se mantiene sin cuantizar en FP32/BF16.

El checkpoint es relevante porque demuestra que la cuantizacion extrema de un MoE de mas de un billon de parametros puede hacerse sin degradar los subespacios sensibles, manteniendo un peso medio de 3,00 bits por peso en las capas MoE y un tamano manejable para despliegue en hardware Blackwell (GB10, sm_121a). Esta pensado para generacion de texto y codigo en ingles, con licencia open weights de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con FFN ReLU al cuadrado, atencion GQA y unidad ErgoResidual; 64 capas |
| Parametros totales | 1.105,6 mil millones (23.219.175.168 segun safetensors del repo de cuantizacion) |
| Parametros activos | 56,9 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFP5 v5 con trellis L=16; 2,50 bpw en up_proj, 3,50 bpw en down_proj, resto FP32/BF16 sin cuantizar |
| Idiomas soportados | Ingles y codigo |
| Licencia | amazon-ergo-open-weights-license (other) |
| Formato de pesos | safetensors (11 shards) + 63 ficheros .tffp5; contenedor TFP5 v5/PWV5 v5 |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de 64 capas con atencion GQA (proyecciones wqkv de [10240, 8192] y wo de [8192, 8192] por capa), una capa densa ReLU al cuadrado en la capa 0 y 63 capas MoE con 256 expertos enrutados por capa mas un experto compartido. Cada experto enrutado usa un MLP sin gating con dos matrices: up_proj [256, 4096, 8192] y down_proj [256, 8192, 4096], con activacion ReLU al cuadrado. Los routers (gate_kernel y router_bias), las normas de salida de experto y las escalas de unidad ErgoResidual se mantienen en BF16/FP32.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El proceso aplica calibracion de Hessiana con descomposicion LDLQ y decodificacion Viterbi sobre ventanas trellis de 16 estados, siguiendo los principios de asignacion asimetrica de bits de SealKV (Yang et al., 2026): los subespacios que pasan por no linealidades que amplifican errores reciben mas bits, y los que los atenuan reciben menos. La asignacion resulta en 157,50 GiB de payload para up_proj y 220,50 GiB para down_proj, mas 0,89 GiB de escalas y factores Sinkhorn. El formato TFP5 v5/PWV5 v5 esta co-disenado con los Tensor Cores de NVIDIA Blackwell (GB10, sm_121a), y el autor reporta una velocidad de decodificacion de 526,9 GWeights/s en ese hardware.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y comprension de codigo (etiqueta de idioma code).
- Razonamiento multi-paso sobre contexto largo, heredado del modelo base.
- Capacidades de mezcla de expertos con 256 expertos enrutados por capa y experto compartido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y codigo.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar pruebas unitarias, aprovechando su entrenamiento en codigo y su naturaleza MoE que activa solo 56,9 mil millones de parametros por token.
- Asistentes de desarrollo en IDE: con 1,1 billones de parametros totales y activacion dispersa, puede ofrecer sugerencias de alta calidad en entornos con GPU Blackwell, manteniendo latencia contenida gracias a la decodificacion trellis acelerada por hardware.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con el modelo base de gran capacidad, desplegado sobre el checkpoint cuantizado para reducir requisitos de memoria.
- Analisis y resumen de documentacion tecnica: el modelo puede procesar y resumir grandes volumenes de texto en ingles, aprovechando la ventana de contexto del modelo base (no confirmada en esta ficha).
- Investigacion sobre cuantizacion: este checkpoint sirve como referencia reproducible para estudiar el impacto de la asignacion asimetrica de bits en MoE con ReLU al cuadrado, comparando contra el modelo bf16 original.
- Despliegue en infraestructura Blackwell: equipos con GB10 pueden ejecutar el modelo en 426,4 GiB, lo que permite servir inferencia de un MoE de un billon de parametros en un nodo con memoria suficiente.
- Generacion de codigo asistida por agentes: si el modelo base soporta tool calling, el checkpoint puede usarse en flujos de razonamiento multi-paso para tareas de refactorizacion o depuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de reconstruccion y velocidad:

| Metrica | Valor reportado |
|---|---|
| Compresion frente a Ergo-bf16 | 5,19x (2,2 TiB a 426,4 GiB) |
| Mejora de W_SNR en down_proj frente a 3,0 bpw uniforme | +3,91 dB sin calibrar / +1,67 dB tras LDLQ |
| Reduccion de MSE en down_proj | 2,46x |
| Velocidad de decodificacion en GB10 sm_121a | 526,9 GWeights/s (+12,6%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 426,4 GiB para el checkpoint completo en formato TFP5 v5; no cabe en GPUs de consumo.
- GPU recomendadas: NVIDIA GB10 (sm_121a) es el objetivo declarado; se requiere hardware Blackwell con soporte para Tensor Cores TFP5 v5/PWV5 v5. Otras GPUs no estan confirmadas.
- Cabe en GPU de consumo: no.
- Opciones de despliegue: el modelo usa libreria custom y formato .tffp5, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion. No se documentan opciones de despliegue en la informacion disponible.
- Latencia y throughput: el autor reporta 526,9 GWeights/s de decodificacion en GB10 sm_121a; no se proporcionan latencias por token ni throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ergo-Asym-TFQ5-3.0bpw (esta ficha) | 1.105,6B | 56,9B | no disponible | amazon-ergo-open-weights-license | safetensors + .tffp5 |
| Amazon-FMR/Ergo-bf16 (modelo base) | 1.105,6B | 56,9B | no disponible | amazon-ergo-open-weights-license | BF16/FP32 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de un billon de parametros con cuantizacion trellis asimetrica en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y codigo; no se documentan capacidades multilingues.
- Al ser una cuantizacion a 3,00 bpw medios en las capas MoE, existe degradacion respecto al modelo bf16 original, aunque el autor reporta que los subespacios criticos se mantienen sin cuantizar.
- El formato .tffp5 y la libreria custom limitan la portabilidad: no funciona con los runners habituales (vLLM, llama.cpp, Ollama, TGI) sin trabajo de integracion.
- Requiere hardware Blackwell (GB10, sm_121a) para aprovechar la decodificacion trellis acelerada; en otro hardware el rendimiento puede ser muy inferior o no funcionar.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en esta ficha.
- La licencia amazon-ergo-open-weights-license es de tipo other; es necesario revisar el fichero LICENSE.md para confirmar las restricciones de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se dispone de informacion sobre sesgos conocidos ni sobre la longitud de contexto del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Ergo-Asym-TFQ5-3.0bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
- Licencia: LICENSE.md en el repositorio de Hugging Face
