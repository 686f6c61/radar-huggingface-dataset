# kindlingai/amazon-ergo-exlr8-k2-k3-k4

## Resumen

Amazon Ergo (EXLR8 k2.5) es una cuantizacion del modelo base Amazon-FMR/Ergo-bf16, publicada por el usuario kindlingai bajo el identificador `kindlingai/amazon-ergo-exlr8-k2-k3-k4`. Se trata de un modelo de generacion de texto de tipo Mixture-of-Experts (MoE) con arquitectura hibrida de atencion: ventana deslizante con RoPE en algunas capas y atencion global sin codificacion posicional (NoPE) en otras, combinada con GQA. El modelo cuenta con 64 capas, de las cuales la primera es un MLP denso y las 63 restantes son capas MoE con 256 expertos enrutados (top-8 con routing sigmoide) y un experto compartido por capa.

La relevancia de esta publicacion radica en el formato de cuantizacion EXLR8, que reduce los pesos de los expertos a una media de 2,5 bits por peso (bpw) tanto en las proyecciones `up` como `down`, manteniendo el experto compartido en K4. Los pesos no pertenecientes a expertos se conservan mayoritariamente en BF16/F32, con 130 matrices preempaquetadas en MXFP8 nativo. El repositorio incluye ademas un drafter DFlash para decodificacion especulativa con tamano de bloque 8.

El modelo esta etiquetado unicamente para ingles, con pipeline de generacion de texto y conversacional. La licencia no esta disponible en la informacion proporcionada, y el autor remite a un fichero `LICENSE.md` interno. El repositorio tiene 1650,2 GB de tamano total, 57.896 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: sliding-window RoPE + global NoPE, GQA, ReLU² no-gated (`ErgoForCausalLM`, `model_type: "ergo"`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con top-8 de 256 expertos enrutados + 1 compartido por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8: expertos enrutados a 2, 2,5 o 3 bits (`up`) y 2, 2,5, 3 o 4 bits (`down`), media 2,5 bpw; experto compartido en K4; matrices densas seleccionadas en MXFP8; resto en BF16/F32 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible (ver `LICENSE.md` del repositorio) |
| Formato de pesos | safetensors (EXLR8 empaquetado, `trellis` `pmul1x-f16`), con manifiesto JSON y drafter separado |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer causal de 64 capas que alterna atencion con ventana deslizante y RoPE con atencion global sin codificacion posicional (NoPE), usando Grouped-Query Attention (GQA). La capa `L0` contiene un MLP denso; las capas `L1` a `L63` son capas MoE con 256 expertos enrutados mediante top-8 con routing sigmoide, mas un experto compartido por capa. Cada experto tiene unicamente dos proyecciones (`up` y `down`), sin proyeccion `gate`, y emplea activacion ReLU² no-gated.

Esta publicacion concreta es una cuantizacion, no un reentrenamiento: no se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica principal es el formato EXLR8 con anchos por capa definidos en un manifiesto (`exlr8-v4-manifest`, `pmul1x-f16`), que asigna 2, 2,5 o 3 bits a `up` y 2, 2,5, 3 o 4 bits a `down` segun la capa, con una media de 2,5 bpw en ambas proyecciones. Los pesos de expertos ocupan 319,27 GiB en 236 ficheros, y los no-expertos 22,55 GiB en 65 ficheros. Se incluye un drafter DFlash de 1,82 GB para decodificacion especulativa con tamano de bloque 8.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` y `conversational`).
- Razonamiento y generacion de codigo: capacidades inferidas del uso previsto del modelo base; no se detallan en la informacion disponible.
- Decodificacion especulativa mediante el drafter DFlash incluido (bloque 8), que acelera la generacion.
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: en`.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta un modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Generacion de texto en ingles a gran escala: el modelo puede servir como backend de generacion en aplicaciones de contenido, aprovechando la cuantizacion a 2,5 bpw para reducir el espacio en disco y la memoria frente al modelo BF16 original.
- Despliegue en infraestructura con VRAM limitada: al reducir los expertos a una media de 2,5 bpw, permite alojar un MoE de 64 capas y 256 expertos por capa en nodos con menos memoria que los necesarios para el checkpoint BF16.
- Decodificacion especulativa de baja latencia: el drafter DFlash incluido (bloque 8) permite acelerar la generacion en entornos de produccion con requisitos de latencia ajustados.
- Chat conversacional en ingles: la plantilla de chat y el `generation_config.json` heredados del modelo base permiten integrarlo directamente en interfaces conversacionales.
- Experimentacion e investigacion sobre cuantizacion extrema: el formato EXLR8 con anchos por capa y manifiesto JSON sirve como caso de estudio para evaluar el impacto de 2,5 bpw en un MoE de routing sigmoide top-8.
- Evaluacion comparativa frente a Amazon Bedrock: el autor cita afirmaciones de terceros sobre resultados superiores a Bedrock en sus evaluaciones, lo que permite usar el modelo como referencia en pruebas A/B propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona una afirmacion de terceros de que el modelo supero a Amazon Bedrock en sus evaluaciones, sin cifras ni metodologia.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 1650,2 GB, con 319,27 GiB en pesos de expertos y 22,55 GiB en pesos densos; el drafter anade 1,82 GB. El checkpoint BF16 del modelo base seria sustancialmente mayor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, se requiere un entorno multi-GPU o con almacenamiento en disco y carga por capas.
- Cabe en GPU consumer: no disponible; el tamano del repositorio hace inviable un despliegue completo en una sola GPU consumer.
- Opciones de despliegue: la libreria indicada es `trellis`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/amazon-ergo-exlr8-k2-k3-k4 | no disponible (MoE top-8 de 256 expertos, 64 capas) | no disponible | EXLR8 safetensors | no disponible | Hugging Face, 57.896 descargas |
| Amazon-FMR/Ergo-bf16 (modelo base) | no disponible | no disponible | BF16 safetensors | no disponible | Hugging Face |
| Amazon Bedrock (referencia citada por el autor) | no disponible | no disponible | servicio gestionado | no disponible | Servicio AWS |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones especificas.
- Limitacion de idioma: el modelo esta etiquetado solo para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: no disponible; el autor remite a `LICENSE.md`, por lo que el uso comercial debe verificarse antes de desplegar.
- La afirmacion de superioridad frente a Amazon Bedrock es una reclamacion de terceros sin datos publicados que la respalden.
- La cuantizacion a 2,5 bpw en los expertos puede degradar la calidad frente al checkpoint BF16; no se aportan metricas de la perdida de rendimiento.
- El repositorio mezcla precisiones (MXFP8, BF16, F32 y EXLR8), lo que exige usar la libreria `trellis` y el manifiesto para una carga correcta.
- Los pesos `mul1` K2/K3/K4 anteriores estan archivados en la rama `mul1-k2-k3-k4`; no deben confundirse con la version actual `exlr8-2p5`.
- Longitud de contexto no documentada: planificar el despliegue sin asumir una ventana concreta.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/amazon-ergo-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Rama con pesos legacy: rama `mul1-k2-k3-k4` (commit `3eaf127a11782aa0a40fca347628abb34a047d0a`) del mismo repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
