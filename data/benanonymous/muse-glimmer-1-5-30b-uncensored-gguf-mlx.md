# benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX

## Resumen

Muse Glimmer 1.5 30B Uncensored es una reedición cuantizada, publicada por el usuario benANONYMOUS, de un modelo de 30.000 millones de parámetros denominado Muse-Glimmer-1.5-30B (autoría atribuida en los metadatos a meta-models). El repositorio combina artefactos en formato GGUF y MLX orientados a inferencia local en Linux y en Apple Silicon, y se distribuye como una build "uncensored", es decir, sin las capas de rechazo típicas de un ajuste alineado.

Su relevancia práctica es doble: por un lado, ofrece cuatro familias de cuantización (IQ1, IQ3, Q3 y Q5) con una estrategia híbrida de precisión mixta que busca conservar precisión en tensores sensibles y comprimir con más agresividad el resto; por otro, la licencia `unlicense` elimina restricciones de uso comercial. Los idiomas declarados en la model card son inglés, chino y japonés. La arquitectura concreta, el número de tokens de entrenamiento y la longitud de contexto no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura interna) |
| Parametros totales | 30B (clase de parámetros declarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1, IQ3, Q3, Q5 (cuantización híbrida de precisión mixta) |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja) |
| Licencia | unlicense |
| Formato de pesos | GGUF y MLX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base (no se indica si es un transformer denso, MoE o híbrido), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO o similares. Lo único documentado es la línea de linaje: `meta-models/Muse-Glimmer-1.5-30B` como modelo base y `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF` como modelo base cuantizado.

El trabajo técnico específico de este repositorio es la cuantización. Se emplea un enfoque híbrido de precisión mixta estructurado en cuatro pasos declarados por el autor: asignación de precisión según sensibilidad de los tensores, preservación selectiva de mayor precisión en las rutas críticas, compresión agresiva del resto de pesos y validación de cada build publicado. El autor advierte explícitamente de que no se publican asignaciones tensor a tensor ni valores efectivos de bits por peso (BPW), y que la etiqueta nominal de cuantización no predice por sí sola calidad ni velocidad. Los tags del repositorio mencionan imatrix y Unsloth como herramientas asociadas al proceso.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y japonés.
- Pipeline declarado como `image-text-to-text` en la ficha de Hugging Face, lo que suele indicar soporte de entrada de imagen; la model card no detalla alcance multimodal ni resolución admitida.
- Build "uncensored": el modelo no aplica filtros de rechazo de contenido, lo que permite usos creativos, de investigación o de rol sin negativas automáticas.
- Cuantización híbrida que permite degradar calidad de forma gradual según la memoria disponible (de IQ1 a Q5).
- Compatibilidad con runtimes GGUF (llama.cpp, llama-server) y con el stack MLX de Apple Silicon.
- Tool calling, function calling, modo thinking y razonamiento multi-paso: no disponible en la documentación.

## Casos de uso

- Inferencia local en estaciones Linux con llama.cpp: el modelo puede servirse con `llama-server` y consumirse mediante una API compatible con OpenAI para prototipos que no pueden salir a la nube.
- Despliegue en MacBook o Mac Studio con Apple Silicon: las builds MLX aprovechan la memoria unificada y permiten ejecutar un modelo de clase 30B sin GPU dedicada.
- Investigación sobre cuantización de baja precisión: las cuatro familias (IQ1 a Q5) permiten comparar de forma controlada el impacto de la compresión en calidad y latencia dentro del mismo modelo base.
- Generación creativa sin filtros: la build uncensored resulta adecuada para escritura de ficción, guiones o role-playing donde los rechazos del modelo alineado serían un obstáculo.
- Evaluación de metodologías híbridas de cuantización: el repositorio documenta su enfoque de sensibilidad-aware allocation y sirve como referencia para otros proyectos de cuantización con imatrix.
- Atención multilingüe inglés-chino-japonés: útil para herramientas internas que necesitan cubrir esos tres mercados sin desplegar modelos separados.
- Pruebas de despliegue en contenedores: los artefactos GGUF son portables entre plataformas y encajan en pipelines de CI o entornos de evaluación aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica tamaños por archivo ni memoria requerida; el tamaño total del repositorio (259,4 GB) agrega todas las cuantizaciones y formatos, por lo que no sirve para estimar una build individual.
- GPU recomendadas: no disponible. La model card solo indica plataformas (Linux y Apple Silicon) y runtimes compatibles.
- Cabe en GPU de consumo: no se puede confirmar sin tamaños por archivo. El autor recomienda consultar la pestaña Files del repositorio y elegir la cuantización más grande que quepa en la memoria disponible.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`, `llama-server -hf ...`) para GGUF; stack MLX para Apple Silicon. Unsloth se cita como flujo de trabajo preferido cuando el formato está soportado. Compatibilidad con vLLM, Ollama y TGI: no documentada.
- Latencia y throughput: no disponibles. El autor advierte de que los kernels del runtime, el ancho de banda de memoria, el offload y la longitud de contexto influyen más que la etiqueta de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B Uncensored (este repo) | 30B | no disponible | unlicense | GGUF y MLX |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (modelo base cuantizado) | 30B | no disponible | no disponible | GGUF |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible | formato original |
| Otras builds de 30B cuantizadas en baja precisión | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de rendimiento comparado, por lo que la comparativa se limita a linaje y formato.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks; cualquier evaluación de calidad debe hacerse empíricamente sobre la propia build.
- Ausencia de filtros de seguridad ("uncensored"): el modelo puede generar contenido sensible, dañino o legalmente problemático; la responsabilidad recae íntegramente en quien lo despliega. No es adecuado para aplicaciones de cara al público sin capas de moderación propias.
- Riesgo de alucinación: no cuantificado, pero aplicable a cualquier modelo de la clase 30B sin datos verificados de evaluación.
- Las cuantizaciones IQ1 e IQ3, por su agresividad, degradan calidad de forma apreciable; no se publican mediciones de esa degradación.
- Los artefactos GGUF y MLX no son intercambiables entre sí; usar el formato incorrecto en el runtime produce errores de carga.
- El tamaño del repositorio (259,4 GB) exige planificar disco y ancho de banda; no conviene descargar el conjunto completo si solo se va a utilizar una cuantización.
- Licencia `unlicense`: no impone restricciones comerciales, pero tampoco ofrece garantías sobre el modelo base ni sobre posibles reclamaciones de terceros derivadas de sus datos de entrenamiento o del ajuste "uncensored".
- Idiomas: solo inglés, chino y japonés; el castellano no está declarado como idioma soportado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/benANONYMOUS/Muse-Glimmer-1.5-30B-Uncensored-GGUF.MLX
- Modelo base (cuantizado que este repo deriva): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base original (referencia en metadatos): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Unsloth (runtime recomendado por el autor): no disponible
- llama.cpp (runtime GGUF mencionado): no disponible
