# mradermacher/Sico-GUI-4B-i1-GGUF

## Resumen

Sico-GUI-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal microsoft/Sico-GUI-4B, un modelo de visión-lenguaje de 4.205.751.296 parámetros (~4,2 mil millones) especializado en la interacción con interfaces gráficas de usuario (GUI). Lo desarrolla Microsoft como modelo base y lo cuantiza mradermacher, autor habitual de cuantizaciones GGUF en Hugging Face, que ofrece esta variante con cuantización ponderada mediante imatrix para preservar la calidad en los formatos de menor tamaño.

El modelo resuelve el problema del control automatizado de interfaces: interpreta capturas de pantalla y genera acciones sobre elementos de la GUI, lo que lo hace útil para agentes de escritorio, automatización de Android y flujos de "computer use". Está etiquetado como gui-agent, mobile-agent, android, computer-use, multimodal, vision-language y agent, lo que indica su orientación específica hacia tareas de agente sobre pantalla en lugar de generación de texto general.

Esta ficha se centra en la distribución cuantizada i1-GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. La licencia MIT facilita su uso comercial, y el repositorio incluye un amplio abanico de cuantizaciones desde IQ1_S (1,6 GB) hasta Q6_K (3,6 GB), además de un archivo imatrix para generar cuantizaciones propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (modelo base microsoft/Sico-GUI-4B); detalles internos no disponibles |
| Parámetros totales | 4.205.751.296 (~4,2 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más archivo imatrix) |
| Idiomas soportados | inglés (según model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1), con archivo imatrix; los archivos mmproj para la parte visual están en el repositorio estático mradermacher/Sico-GUI-4B-GGUF |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-4B es un modelo vision-language orientado a agentes de GUI, según las etiquetas de la model card (multimodal, vision-language, gui-agent). La información disponible no detalla la arquitectura interna (tipo de vision encoder, número de capas, mecanismo de atención ni composición del dataset de entrenamiento). Tampoco se especifican el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado específico para tareas de agente.

La distribución de mradermacher aplica cuantización ponderada con imatrix (importance matrix) generada a partir del modelo original, lo que permite preservar mejor la calidad en cuantizaciones agresivas. La model card indica que la versión estática (sin imatrix) está disponible en un repositorio separado y que los archivos mmproj necesarios para la parte visual se alojan en ese repositorio estático, no en el i1. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de imágenes y capturas de pantalla (modelo vision-language).
- Generación de acciones sobre interfaces gráficas: el modelo está orientado a gui-agent y computer-use.
- Automatización de Android y agentes móviles (etiquetas mobile-agent, android).
- Razonamiento multimodal sobre el estado de una pantalla para decidir el siguiente paso.
- Soporte conversacional (etiqueta conversational en el repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede interpretar capturas de pantalla de una app y generar acciones sobre los elementos visibles, integrándose en pipelines de QA para validar flujos de usuario sin scripts frágiles basados en coordenadas fijas.
- Agentes de escritorio para tareas repetitivas: dado su enfoque computer-use, puede recibir una captura del escritorio y decidir el siguiente clic o campo a rellenar, útil para automatizar procesos administrativos internos.
- Asistentes de accesibilidad: interpretar la pantalla y describir o ejecutar acciones en nombre de usuarios con dificultades motoras, aprovechando la comprensión visual del modelo.
- Automatización de RPA asistida por visión: sustituir selectores DOM o de accesibilidad por comprensión visual de la GUI, lo que permite operar sobre aplicaciones heredadas o sin API.
- Agentes móviles de atención al cliente: un agente que navega por la app del cliente para resolver consultas guiadas paso a paso, con la ventaja de ejecutarse en local gracias a las cuantizaciones de 2-3 GB.
- Prototipado de agentes de navegador o de escritorio en entornos con recursos limitados: al caber en GPU de consumo con cuantización Q4_K_M (2,8 GB), permite iterar sobre políticas de agente sin depender de infraestructura cloud.
- Investigación en evaluación de agentes GUI: servir como modelo de referencia ligero para comparar estrategias de prompting visual y de planificación multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-4 GB según cuantización (IQ1_S ~1,6 GB, Q4_K_M ~2,8 GB, Q6_K ~3,6 GB), más el archivo mmproj del componente visual y el contexto KV cache.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) para cuantizaciones Q4-Q6; GPU de datacenter (A100, H100) no necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 6 GB o más; las cuantizaciones IQ2-IQ3 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp); el formato GGUF es compatible con estas herramientas. Para la parte visual es necesario cargar el archivo mmproj del repositorio estático.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B (esta ficha, i1-GGUF) | ~4,2 B | no disponible | GUI-agent multimodal | MIT | GGUF vía mradermacher; base en microsoft/Sico-GUI-4B |
| Modelos GUI-agent de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado principalmente para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La longitud de contexto no está documentada, lo que dificulta planificar tareas de agente con historiales largos de capturas de pantalla.
- Riesgo de alucinación en la interpretación de elementos de la GUI: puede generar acciones sobre coordenadas o elementos inexistentes, especialmente en cuantizaciones agresivas (IQ1, IQ2, Q2_K).
- Las cuantizaciones por debajo de Q3 degradan notablemente la calidad; la propia model card marca Q2_K_S como "very low quality" y IQ1 como "for the desperate".
- Los archivos mmproj para la parte visual no están en este repositorio i1, sino en el estático; hay que descargarlos por separado para usar el modelo como vision-language.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base original de Microsoft por si añaden restricciones adicionales.
- No se documentan sesgos específicos ni evaluaciones de seguridad; en producción conviene añadir validación de acciones y límites de ejecución para agentes que controlan interfaces reales.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026, por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sico-GUI-4B-i1-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Sico-GUI-4B-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Sico-GUI-4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
