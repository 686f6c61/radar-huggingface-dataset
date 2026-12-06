# mradermacher/asenavln-4b-i1-GGUF

## Resumen

ASENAVLN-4B es un modelo de visión-lenguaje orientado a navegación (vision-language-navigation) y robótica encarnada (embodied AI), desarrollado originalmente por NVIDIA. El modelo base es `nvidia/asenavln-4b`, con 4.418.300.416 parámetros totales, y esta ficha documenta la versión cuantizada en formato GGUF publicada por mradermacher bajo el identificador `mradermacher/asenavln-4b-i1-GGUF`. La cuantización permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precisión completa.

El modelo resuelve el problema de la navegación visual: dado un entorno percibido mediante imágenes y una instrucción en lenguaje natural, el modelo genera acciones o decisiones de navegación para un agente robótico. Es relevante porque combina percepción visual y razonamiento lingüístico en un único transformer de 4B parámetros, lo que lo hace desplegable en plataformas con recursos limitados.

La versión aquí descrita es una cuantización de tipo imatrix (i1) generada por mradermacher, con 25 variantes de cuantización que van desde IQ1_S (1,3 GB) hasta Q6_K (3,7 GB). La licencia del modelo base es `nvidia-oneway-noncommercial`, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (detalles específicos no disponibles) |
| Parámetros totales | 4.418.300.416 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-oneway-noncommercial |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `nvidia/asenavln-4b` en la documentación proporcionada. Por los tags y el pipeline (`robotics`, `vision-language-navigation`, `embodied-ai`) se trata de un modelo multimodal que procesa imágenes junto con instrucciones textuales para producir decisiones de navegación. El tamaño de 4.418.300.416 parámetros indica un transformer de aproximadamente 4B parámetros.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o innovaciones técnicas específicas no están disponibles en la información proporcionada. La versión documentada aquí es una cuantización imatrix (i1) del modelo original, generada con un fichero imatrix (`asenavln-4b.imatrix.gguf`) para mejorar la calidad de las cuantizaciones de baja precisión. Se ofrecen también cuantizaciones estáticas en el repositorio `mradermacher/asenavln-4b-GGUF`.

## Capacidades

- Navegación visual: procesa imágenes del entorno y genera decisiones de navegación para agentes robóticos.
- Comprensión visión-lenguaje: interpreta instrucciones en lenguaje natural combinadas con entrada visual.
- Razonamiento encarnado (embodied AI): orientado a la toma de decisiones en entornos físicos.
- Conversación: el tag `conversational` sugiere soporte de interacción multi-turno, aunque no se detalla el formato.
- Idiomas: únicamente inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe imágenes de la cámara del robot e instrucciones como "ve a la cocina", generando decisiones de movimiento. Su tamaño de 4B permite ejecución en el propio robot o en un equipo cercano con GPU de consumo.
- Drones de inspección: integrado en la carga útil para interpretar imágenes de estructuras e identificar rutas de vuelo seguras, aprovechando la cuantización Q4_K_M (2,8 GB) para hardware embebido con GPU.
- Asistentes de accesibilidad: guiar a personas con discapacidad visual mediante descripción del entorno y sugerencias de navegación, ejecutando el modelo en un dispositivo local.
- Investigación en robótica encarnada: servir como componente de percepción-decisión en pipelines de investigación, con cuantizaciones ligeras (IQ2/IQ3) para experimentación rápida en GPUs de 8 GB.
- Simulación y evaluación de agentes: desplegar el modelo en entornos simulados (Gazebo, Isaac Sim) para evaluar políticas de navegación sin necesidad de hardware de datacenter.
- Prototipado de vehículos autónomos a escala reducida: usar el modelo para tareas de seguimiento de trayectorias en plataformas tipo rover con Jetson o GPU de consumo.
- Despliegue en el edge con llama.cpp: la disponibilidad de cuantizaciones desde 1,3 GB permite ejecutar el modelo en dispositivos con poca VRAM para tareas de navegación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - i1-IQ1_S: ~1,3 GB
  - i1-IQ2_M: ~1,8 GB
  - i1-IQ3_M: ~2,2 GB
  - i1-Q4_K_M: ~2,8 GB (recomendado por el autor como equilibrio velocidad/calidad)
  - i1-Q5_K_M: ~3,3 GB
  - i1-Q6_K: ~3,7 GB
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100, H100 para las variantes de mayor precisión.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs consumer con 6 GB o más de VRAM; las variantes IQ1/IQ2 caben en 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base usa transformers. Los ficheros mmproj (proyector multimodal) están en el repositorio estático `mradermacher/asenavln-4b-GGUF`, no en este repositorio i1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| asenavln-4b (este, cuantizado) | 4,42B | no disponible | nvidia-oneway-noncommercial | GGUF | Navegación visión-lenguaje |
| nvidia/asenavln-4b (base) | 4,42B | no disponible | nvidia-oneway-noncommercial | safetensors | Pesos originales |
| mradermacher/asenavln-4b-GGUF (estático) | 4,42B | no disponible | nvidia-oneway-noncommercial | GGUF | Cuantizaciones estáticas, incluye mmproj |

No se dispone de información sobre otros modelos comparables de navegación visión-lenguaje en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia `nvidia-oneway-noncommercial`: el uso comercial está restringido. Es imprescindible revisar el fichero LICENSE del modelo base antes de cualquier despliegue en producción.
- Idioma: el modelo solo soporta inglés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado principalmente con datos en inglés puede heredar sesgos de esos datasets.
- Riesgo de alucinación: en tareas de navegación, una decisión incorrecta puede tener consecuencias físicas; se recomienda validación y mecanismos de seguridad en el agente robótico.
- Cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K): el propio autor advierte de calidad degradada ("for the desperate", "very low quality"); no son adecuadas para producción.
- Los ficheros mmproj necesarios para la parte visual no están en este repositorio i1, sino en el repositorio estático; hay que descargarlos por separado para usar la funcionalidad multimodal.
- Longitud de contexto no documentada: limita la planificación de conversaciones o instrucciones largas.
- Fecha de creación del repositorio (2026-12-03): verificar la vigencia y posibles actualizaciones del modelo base.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/asenavln-4b-i1-GGUF
- Modelo base: https://huggingface.co/nvidia/asenavln-4b
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/asenavln-4b-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#asenavln-4b-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
