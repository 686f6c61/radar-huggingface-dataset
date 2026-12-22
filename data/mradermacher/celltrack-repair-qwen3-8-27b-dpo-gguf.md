# mradermacher/CellTrack-Repair-Qwen3.8-27B-DPO-GGUF

## Resumen

CellTrack-Repair-Qwen3.8-27B-DPO-GGUF es la version cuantizada en formato GGUF del modelo eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO, un modelo de lenguaje de 26.895.998.464 parametros (~27B) orientado a tareas de microscopia, seguimiento celular (cell tracking) y flujos agenticos, segun las etiquetas del repositorio. La cuantizacion ha sido realizada por mradermacher, un autor habitual de repositorios GGUF en Hugging Face, y publica el modelo en 13 variantes de cuantizacion estaticas mas dos ficheros mmproj para el componente multimodal.

El modelo base esta construido sobre la familia Qwen3.8 (segun el nombre del identificador) y ha sido afinado mediante DPO (Direct Preference Optimization) sobre el dataset eternalaudrey/CellTrack-Repair-Bench. Su relevancia actual reside en que ofrece una via de despliegue local y ligera (GGUF con llama.cpp, Ollama, LM Studio y similares) de un modelo especializado en analisis de imagenes de microscopia y razonamiento agentico, un nicho poco cubierto por los modelos generalistas.

Este repositorio no contiene pesos en safetensors, sino exclusivamente ficheros GGUF derivados del modelo base y publicados bajo licencia Apache 2.0. El repo ocupa 189.8 GB en total debido a la acumulacion de todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, segun identificador del modelo); no se detalla en la informacion disponible |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas derivadas del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO. Por el identificador se infiere que parte de la familia Qwen3.8 de ~27B parametros, aunque no se especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de capas o cabezas. El modelo ha sido afinado con DPO (Direct Preference Optimization), segun la etiqueta `dpo` del repositorio, lo que indica un ajuste por preferencias tras un entrenamiento supervisado previo.

El dataset asociado es eternalaudrey/CellTrack-Repair-Bench, lo que sugiere un entrenamiento orientado a tareas de reparacion y seguimiento celular en imagenes de microscopia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF adicional ni innovaciones tecnicas como decodificacion especulativa. La cuantizacion la realiza mradermacher mediante conversion a GGUF con cuantizaciones estaticas (no se ofrecen, por el momento, cuantizaciones con imatrix o ponderadas).

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Razonamiento agentico y multi-paso (etiquetas `agentic` y `dpo`).
- Analisis de imagenes de microscopia y tareas de seguimiento celular (etiquetas `microscopy`, `cell-tracking`).
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesar entradas visuales junto al texto.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling ni un modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Seguimiento celular en imagenes de microscopia: el modelo puede analizar fotogramas de video de microscopia para identificar y seguir celulas a lo largo del tiempo, aprovechando su entrenamiento especifico en `cell-tracking` y su componente multimodal mmproj.
- Reparacion de trayectorias de seguimiento: dado un conjunto de trayectorias con errores (roturas, identidades intercambiadas), el modelo puede proponer correcciones, que es precisamente la tarea sugerida por el nombre "CellTrack-Repair".
- Asistente agentico en pipelines de analisis de imagen: integrado en un flujo con herramientas externas, el modelo puede decidir que operacion aplicar sobre una imagen o trayectoria y generar la siguiente accion en un bucle multi-paso.
- Despliegue local en laboratorio: al estar disponible en GGUF, puede ejecutarse en estaciones de trabajo con GPU consumer o incluso en CPU, evitando enviar imagenes de microscopia a servicios en la nube por motivos de confidencialidad.
- Prototipado rapido de pipelines de bioimagen: las cuantizaciones Q4_K_S o Q4_K_M (15.7-16.9 GB) permiten iterar rapidamente en una RTX 4090 o similar sin necesidad de infraestructura de servidor.
- Generacion de informes tecnicos en ingles sobre resultados de seguimiento: el modelo puede redactar resumenes textuales de las trayectorias analizadas, aprovechando su naturaleza conversacional.
- Evaluacion comparativa de algoritmos de tracking: el modelo puede actuar como juez o asistente para comparar salidas de distintos algoritmos sobre el benchmark CellTrack-Repair-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~11.2 GB
  - Q3_K_S: ~12.2 GB
  - Q3_K_M: ~13.6 GB
  - Q3_K_L: ~14.9 GB
  - IQ4_XS: ~15.6 GB
  - Q4_K_S: ~15.7 GB
  - Q4_K_M: ~16.9 GB
  - Q5_K_S: ~18.8 GB
  - Q5_K_M: ~19.5 GB
  - Q6_K: ~22.2 GB
  - Q8_0: ~28.7 GB
  - mmproj (componente multimodal): 0.7-1.0 GB adicionales
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones Q4_K_S/Q4_K_M caben en una RTX 4090 (24 GB) con margen para KV cache; Q8_0 requiere una GPU de 32 GB o superior (A100 40GB, H100, RTX 5090) o repartir entre varias GPU.
- Cabe en GPU consumer: si, las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090). Las cuantizaciones Q5 y Q6 requieren 24 GB o mas; Q8_0 no cabe en consumer de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El repositorio tambien es compatible con transformers y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El modelo es un fine-tuning especializado en microscopia y cell tracking sobre una base Qwen3.8 de ~27B; no se han identificado en la informacion disponible alternativas directas de la misma categoria (mismo tamano y misma tarea especializada) con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles y en un dominio muy concreto (microscopia), es probable que su comportamiento fuera de ese dominio sea limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de analisis de imagen y generacion de texto cientifico el riesgo de alucinacion existe y debe mitigarse con verificacion humana.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); no se especifica la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y el dataset asociado pueden tener sus propias condiciones que conviene revisar antes de un despliegue comercial.
- Caveats para produccion: las cuantizaciones estaticas de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; mradermacher recomienda Q4_K_S o Q4_K_M para uso general. No hay cuantizaciones con imatrix disponibles en el momento de la publicacion, lo que puede afectar a la calidad de las cuantizaciones bajas. El repositorio ocupa 189.8 GB, por lo que conviene descargar solo la variante necesaria. La fecha de creacion (2026-12-21) y el identificador Qwen3.8 corresponden a metadatos del Hub; verificar la vigencia del modelo base antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CellTrack-Repair-Qwen3.8-27B-DPO-GGUF
- Modelo base: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO
- Dataset: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#CellTrack-Repair-Qwen3.8-27B-DPO-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Paper referenciado en las etiquetas: arxiv:2612.30657 (no se proporciona URL directa en la informacion disponible)
