# goutam/Ergo-REAP-192E-MXFP4

## Resumen

Ergo-REAP-192E-MXFP4 es una version comprimida del modelo Amazon Ergo, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por Amazon. La compresion la ha realizado el usuario independiente goutam mediante la tecnica REAP (expert pruning), reduciendo el numero de expertos enrutados por capa de 256 a 192, lo que rebaja el total de parametros de aproximadamente 1,1 billones a unos 835.000 millones. Los expertos conservados son copias exactas en precision MXFP4 de los pesos originales, sin reentrenamiento ni recuantizacion adicional.

El interes de esta ficha radica en que permite ejecutar un modelo de escala frontera con un ahorro de memoria de aproximadamente el 23 % (de 626 GB a 482 GB de checkpoint) manteniendo intactos el enrutamiento top-8 con experto compartido, la atencion y el tokenizer originales. La perdida de calidad se concentra, segun el autor, en conocimiento factual poco frecuente. Esta pensado para despliegues en vLLM con soporte especifico para Ergo.

Se trata de un derivado no oficial, no afiliado ni respaldado por Amazon, distribuido bajo la Amazon Ergo Open-Weights License y limitado al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con experto compartido y enrutamiento top-8 |
| Parametros totales | 834.901.929.792 (aprox. 835B) |
| Parametros activos | Aprox. 55B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit empaquetado, pesos originales sin recuantizar); KV cache en fp8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (incluye Acceptable Use Policy, Exhibit A) |
| Formato de pesos | safetensors |
| Expertos enrutados por capa MoE | 192 de 256 (pruning REAP) |
| Tamano del checkpoint | 482,1 GB |
| Memoria de acelerador recomendada | Aprox. 450 GiB mas KV cache |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer MoE con 256 expertos enrutados por capa y un experto compartido, activando 8 expertos por token. Esta version aplica REAP (expert pruning) para retener 192 de los 256 expertos en cada capa, seleccionados segun el criterio del autor y documentados en el fichero `reap_kept_experts.json`, que lista los indices originales (0-255) conservados por capa. El resto de componentes (atencion, tokenizer, plantilla de chat, enrutamiento top-8 mas experto compartido) permanece inalterado.

Los pesos de los expertos conservados son copias bit-exactas de los originales en MXFP4, sin recuantizacion ni fine-tuning posterior. No se aplico alineamiento de seguridad adicional tras el pruning. Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y tecnicas de RLHF/DPO del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso con soporte de modo de razonamiento (parser `ergo` en vLLM).
- Generacion de codigo (etiqueta `coding` en el modelo).
- Tool calling / function calling nativo (parser `ergo` y `--enable-auto-tool-choice` en vLLM).
- Despliegue con expert parallelism y tensor parallelism en vLLM.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistencia conversacional de largo alcance: el modelo puede mantener dialogos multi-turno en ingles con un coste de activacion de solo 55B parametros por token, lo que lo hace viable en infraestructuras con multiples GPU.
- Generacion de codigo en pipelines de produccion: al soportar tool calling y auto tool choice en vLLM, puede integrarse en flujos de CI/CD o agentes de codigo que invocan herramientas externas.
- Agentes autonomos con razonamiento multi-paso: el modo de razonamiento y el parser `ergo` permiten construir agentes que planifican y ejecutan subtareas secuenciales.
- Servicio de inferencia a gran escala: con 835B de parametros totales pero 55B activos, ofrece un equilibrio entre calidad y coste computacional adecuado para endpoints de API con alta concurrencia.
- Investigacion sobre compresion de MoE: el fichero `reap_kept_experts.json` y la conservacion bit-exacta de pesos lo convierten en un caso de estudio para evaluar el impacto del pruning de expertos.
- Sustitucion del modelo base en entornos con memoria limitada: reduce el checkpoint de 626 GB a 482 GB, permitiendo desplegar en configuraciones de GPU que no admitirian el Ergo original.
- Fine-tuning posterior en dominio: al no incluir alineamiento adicional, sirve como base para ajuste supervisado en tareas especificas en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 450 GiB de memoria de acelerador para los pesos, mas el espacio de KV cache (configurable en fp8).
- GPU recomendadas: multiples A100 (80 GB) o H100 (80 GB) en configuracion tensor-parallel; se necesita un minimo de 6 GPU de 80 GB solo para pesos, con margen adicional para KV cache.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU.
- Despliegue recomendado: vLLM con la imagen oficial `vllm/vllm-openai:amazon-fmr-ergo`, usando `--tensor-parallel-size`, `--enable-expert-parallel` y `--kv-cache-dtype fp8`.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.99` (ya configurados en `generation_config.json`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Expertos por capa | Checkpoint | Licencia |
|---|---|---|---|---|---|
| Ergo-REAP-192E-MXFP4 | Aprox. 835B | Aprox. 55B | 192 (REAP) | 482 GB | Amazon Ergo Open-Weights |
| Amazon-FMR/Ergo (base) | Aprox. 1,1T | Aprox. 55B | 256 | 626 GB | Amazon Ergo Open-Weights |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Derivado no oficial: no esta afiliado ni respaldado por Amazon.
- Perdida de calidad esperada en conocimiento factual poco frecuente y detalles finos, segun el autor.
- No se aplico fine-tuning ni alineamiento de seguridad adicional tras el pruning.
- Riesgo de alucinacion inherente al modelo base; se recomienda verificar hechos importantes.
- Soporte unicamente en ingles.
- Longitud de contexto no documentada en la informacion disponible.
- Uso comercial sujeto a la Amazon Ergo Open-Weights License y su Acceptable Use Policy; es necesario revisar los terminos antes de desplegar en produccion.
- Requiere hardware de clase centro de datos (multiples GPU de 80 GB); no apto para entornos de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goutam/Ergo-REAP-192E-MXFP4
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- Licencia del modelo base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
