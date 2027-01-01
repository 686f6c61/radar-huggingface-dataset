# mradermacher/Madior-1-GGUF

## Resumen
Madior-1-GGUF es la colección de cuantizaciones estáticas en formato GGUF de Madior-1, un modelo base desarrollado por SomeSong y especializado en generación de código, Three.js, diseño web y generación 3D. La cuantización la ha realizado mradermacher, un cuantizador conocido de la comunidad, y distribuye versiones desde Q2_K (3,1 GB) hasta f16 (15,6 GB), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados.

El modelo ocupa el nicho de asistencia al desarrollo frontend y gráfico web: los tags indican entrenamiento con QLoRA sobre un modelo base y capacidades conversacionales en inglés. No se publican detalles de arquitectura, número de parámetros ni longitud de contexto en la información disponible, por lo que la evaluación se basa en el empaquetado GGUF y los casos de uso implícitos en sus etiquetas.

Es relevante ahora porque permite desplegar localmente un asistente generador de código Three.js y escenas 3D sin depender de API externas, con una licencia personalizada (inf-technology-model-license) que debe revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SomeSong/Madior-1) |
| Parámetros totales | no disponible (el recuento del repo no está verificado y no debe inferirse) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | inf-technology-model-license (other) |
| Formato de pesos | GGUF (cuantizaciones estáticas; el original en safetensors está en SomeSong/Madior-1) |

## Arquitectura y entrenamiento
No se ha publicado en la información disponible la arquitectura del modelo base (transformer, MoE u otra), su número de parámetros, ni la composición del dataset de entrenamiento. La model card de esta cuantización únicamente indica que Madior-1 fue entrenado presumiblemente con QLoRA (tag `qlora`) y que está orientado a código, Three.js, diseño web y generación 3D.

La cuantización la realizó mradermacher con la herramienta de conversión de GGUF (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`). No se ofrecen cuantizaciones con imatrix/weighted por parte del autor. No se dispone de información sobre RLHF, DPO ni innovaciones técnicas en decodificación o atención.

## Capacidades
- Generación de código: orientado a JavaScript y Three.js, según los tags del modelo.
- Diseño web: asistencia en maquetación y estilado frontend.
- Generación 3D: capacidad declarada para generar escenas y código 3D con Three.js.
- Conversacional: tag `conversational` y pipeline `text-generation`.
- Compatible con endpoints: tag `endpoints_compatible`, lo que sugiere uso mediante API de inferencia compatible con Hugging Face Endpoints.
- Idiomas: solo inglés declarado.
- Tool calling, agentes, visión, audio: no disponibles en la información proporcionada.

## Casos de uso
- Generación de escenas Three.js desde una descripción textual: el modelo puede emitir código JavaScript que construya una escena 3D con geometrías, luces y materiales; la especialización en `threejs` y `3d-generation` lo hace adecuado para prototipado rápido.
- Asistente de desarrollo frontend en el IDE: integración vía llama.cpp o extensiones locales para autocompletar y corregir código de interfaz web en inglés.
- Generación de componentes web estáticos en pipelines de build: uso como paso de generación en scripts que producen plantillas HTML/CSS/JS a partir de especificaciones, dado el tag `web-design`.
- Aprendizaje y demostraciones educativas de Three.js: explicar y generar ejemplos de código 3D con comentarios, útil en tutorías técnicas en inglés.
- Prototipado de visualizadores 3D en local sin coste de API: al disponer de cuantizaciones Q4_K_S de 4,6 GB, puede ejecutarse en una GPU de consumo (por ejemplo, RTX 3060 con 12 GB) para generar y probar escenas sin conexión.
- Evaluación comparativa de cuantizaciones: uso de los distintos niveles (Q2_K a f16) para medir la degradación de calidad en tareas de generación de código, aprovechando el rango amplio de cuantizaciones disponibles.
- Integración como endpoint compatible: al marcarse `endpoints_compatible`, puede desplegarse en infraestructura de inferencia con API HTTP para equipos pequeños que necesiten generación de código 3D centralizada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza gráficas generales de perplejidad de tipos de cuantización del cuantizador (ikawrakow y Artefact2), sin datos específicos de Madior-1.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaños GGUF publicados): desde ~3,1 GB en Q2_K hasta ~15,6 GB en f16; Q4_K_M ocupa 4,8 GB y Q5_K_M 5,6 GB.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible; por tamaño de archivo, un modelo de este rango cabe en RTX 3060/4060 (12 GB) en Q5_K_M, RTX 4090 o A100 para mayor margen y contextos largos.
- Compatibilidad con GPU de consumo: sí, en cualquiera con 6 GB o más usando Q4_K_S/Q4_K_M (4,6–4,8 GB de pesos); las versiones Q3 y Q2 reducen aún más el requisito.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como text-generation-webui; no se indica soporte específico de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada. Las alternativas naturales serían otros modelos de generación de código de tamaño similar cuantizados en GGUF por el mismo autor, pero no se ha facilitado una tabla comparativa; por tanto: no disponible.

## Limitaciones y advertencias
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Datos insuficientes: no se publican arquitectura, número de parámetros, contexto ni datos de entrenamiento, lo que dificulta la evaluación rigurosa.
- Licencia personalizada: `inf-technology-model-license` con enlace a la licencia de OpenCoder-8B-Instruct; se debe verificar antes de cualquier uso comercial.
- Riesgo de alucinación en generación de código: sin benchmarks ni evaluaciones, no hay garantía de corrección sintáctica ni semántica del código generado; se recomienda validación en CI.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad en tareas de código; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M.
- Sin cuantizaciones imatrix/weighted por el autor, lo que puede reducir la calidad respecto a cuantizaciones ponderadas equivalentes.
- No hay evidencia de soporte de tool calling, agentes ni multi-turno avanzado más allá del tag conversacional.
- El repositorio no presenta descargas ni likes, sin señales de comunidad que avalen su robustez.

## Enlaces
- Modelo GGUF: https://huggingface.co/mradermacher/Madior-1-GGUF
- Modelo base: https://huggingface.co/SomeSong/Madior-1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Madior-1-GGUF
- Licencia: https://huggingface.co/infly/OpenCoder-8B-Instruct/blob/main/LICENSE
- Referencia de uso GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
