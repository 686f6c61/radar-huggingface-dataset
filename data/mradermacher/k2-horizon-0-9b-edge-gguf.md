# mradermacher/K2-Horizon-0.9B-Edge-GGUF

## Resumen

K2-Horizon-0.9B-Edge-GGUF es la version cuantizada en formato GGUF del modelo K2-Horizon-0.9B-Edge, publicado por el usuario mradermacher a partir del modelo base de arref. Se trata de un modelo de 1.078.285.824 parametros (aproximadamente 1.078 millones, etiquetado comercialmente como 0.9B) disenado para despliegue en el borde (edge), con enfasis en tool use y calibracion, segun las etiquetas de la model card.

El modelo emplea una arquitectura de tipo MLP-only, una variante poco comun que prescinde de mecanismos de atencion clasicos, y ha pasado por un proceso de ajuste con DPO (Direct Preference Optimization) segun los tags declarados. Esta orientado a conversacion y uso de herramientas, con licencia Apache 2.0 y soporte unicamente para ingles.

Su relevancia practica radica en que ofrece un modelo de menos de 1.100 millones de parametros con cuantizaciones que van desde 0,5 GB (Q2_K) hasta 2,3 GB (f16), lo que permite ejecutarlo en hardware muy modesto, incluidas CPU y GPUs de consumo, con compatibilidad con Ollama y llama.cpp. El repositorio acumula 477 descargas y no registra likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP-only (segun tag de la model card; sin atencion clasica declarada) |
| Parametros totales | 1.078.285.824 (~1,08B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "mlp-only", lo que indica una arquitectura basada en capas densas sin mecanismos de atencion tradicionales, aunque no se proporcionan detalles sobre el numero de capas, dimensiones ocultas ni el mecanismo exacto de mezcla de informacion entre posiciones. Los tags tambien mencionan "calibration" y "dpo", lo que sugiere que el modelo fue calibrado y ajustado mediante Direct Preference Optimization para alinear sus respuestas con preferencias humanas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo base es arref/K2-Horizon-0.9B-Edge, y esta version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf segun los comentarios de la model card).

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag "conversational" y el pipeline declarado.
- Soporte de tool use / function calling, explicitamente indicado en los tags ("tool-use").
- Capacidades de calibracion y ajuste por preferencias (DPO), orientadas a respuestas mas alineadas.
- Uso en entornos de borde (edge), por su tamano reducido y cuantizaciones ligeras.
- Compatibilidad con Ollama y llama.cpp para despliegue local.
- No se declaran capacidades de vision, audio, razonamiento multi-paso avanzado ni multilingueismo; el modelo es solo en ingles.

## Casos de uso

- Asistentes conversacionales locales en dispositivos con recursos limitados: con cuantizaciones Q4_K_M (0,8 GB) o Q5_K_M (0,9 GB), el modelo puede ejecutarse en CPU o en GPUs integradas para mantener conversaciones en ingles sin conexion a la nube.
- Agentes de tool calling en aplicaciones de escritorio: el tag "tool-use" sugiere que el modelo puede invocar funciones o APIs externas, integrándose en flujos de automatizacion local donde se necesite un modelo pequeno que quepa en memoria.
- Prototipado rapido de pipelines de IA generativa: al ser compatible con Ollama y llama.cpp, permite validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Clasificacion y enrutamiento de consultas en ingles: su tamano permite desplegarlo como componente de bajo coste para tareas de etiquetado o enrutamiento dentro de sistemas mayores.
- Educacion y experimentacion con arquitecturas MLP-only: investigadores pueden estudiar el comportamiento de un modelo sin atencion clasica en tareas conversacionales y de uso de herramientas.
- Despliegue en entornos embebidos o edge computing: las cuantizaciones Q2_K (0,5 GB) y Q3_K_S (0,6 GB) permiten ejecutar el modelo en dispositivos con menos de 1 GB de RAM dedicada, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 2,3 GB (f16), segun la cuantizacion elegida; con overhead de contexto y runtime, se recomienda al menos 1-2 GB adicionales.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M o superiores; para f16 se recomienda al menos 4 GB. No se requieren A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (tag "ollama" en la model card), y potencialmente otros runtimes compatibles con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-0.9B-Edge-GGUF | ~1,08B | no disponible | Apache 2.0 | GGUF | Hugging Face (mradermacher) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face (Alibaba) |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Apache 2.0 | safetensors, GGUF | Hugging Face (HuggingFaceTB) |

Nota: los datos de los modelos comparables provienen de conocimiento general y no de la informacion proporcionada; se incluyen como referencia orientativa. No se dispone de benchmarks que permitan comparar el rendimiento de K2-Horizon-0.9B-Edge con estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacidad multilingue, por lo que su uso en castellano u otros idiomas no esta garantizado.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- La arquitectura MLP-only es poco comun y no hay evidencia publicada sobre su rendimiento frente a transformers con atencion en tareas complejas; el riesgo de alucinacion y de degradacion en razonamiento multi-paso es desconocido.
- Las cuantizaciones Q2_K y Q3_K_S, aunque muy ligeras, implican perdida notable de calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (arref/K2-Horizon-0.9B-Edge) debe verificarse por si tuviera condiciones adicionales no reflejadas en esta ficha.
- El repositorio tiene 0 likes y 477 descargas, lo que indica una adopcion limitada y poca validacion comunitaria.
- No hay benchmarks publicados, por lo que no es posible evaluar objetivamente su calidad frente a alternativas.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/mradermacher/K2-Horizon-0.9B-Edge-GGUF
- Modelo base: https://huggingface.co/arref/K2-Horizon-0.9B-Edge
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#K2-Horizon-0.9B-Edge-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
