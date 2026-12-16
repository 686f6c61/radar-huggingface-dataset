# HorizonRobotics/HWM-0-HandsOn

## Resumen

HWM-0 HandsOn es un checkpoint de política (policy) publicado por HorizonRobotics bajo el identificador `HorizonRobotics/HWM-0-HandsOn`. No es un modelo de lenguaje generativo al uso, sino un modelo orientado a robótica (pipeline `robotics`) destinado a la suite de evaluación simulada oficial HandsOn. El snapshot incluye el checkpoint de la política, la configuración de inferencia, un codificador de texto congelado y un VAE de vídeo, lo que sugiere una arquitectura de política visuomotora condicionada por instrucciones en lenguaje natural y por observaciones visuales.

El repositorio ocupa 17,3 GB y se distribuye en formato `safetensors` con la librería `hwm` y la etiqueta `diffusers`, lo que apunta a un componente de generación o difusión de acciones/observaciones dentro del pipeline robótico. La información pública disponible es muy limitada: la model card apenas describe el contenido del snapshot y un comando de verificación de integridad (`sha256sum --check SHA256SUMS`), sin detallar arquitectura, número de parámetros, licencia ni idiomas.

Su relevancia radica en que permite reproducir la evaluación HandsOn de forma local y verificar la integridad de los pesos, algo habitual en investigación en robótica donde la reproducibilidad de las políticas entrenadas es crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline `robotics`, librería `hwm`; incluye codificador de texto congelado y VAE de vídeo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 17,3 GB |
| Pipeline | robotics |
| Librería | hwm |
| Etiquetas | hwm, diffusers, safetensors, robotics |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura en la model card. Los metadatos indican que el snapshot contiene un checkpoint de política, configuración de inferencia, un codificador de texto congelado y un VAE de vídeo. La combinación de codificador de texto congelado, VAE de vídeo y la etiqueta `diffusers` es coherente con una política de tipo difusión condicionada por instrucciones textuales y observaciones visuales, pero el autor no confirma explícitamente el tipo de red, el número de parámetros ni el esquema de difusión.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens o episodios, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente describe el propósito del snapshot (evaluación simulada HandsOn) y el procedimiento de verificación de descarga manual mediante `sha256sum --check SHA256SUMS`.

## Capacidades

- Política robótica para la suite de evaluación simulada HandsOn.
- Condicionamiento por instrucciones en lenguaje natural mediante un codificador de texto congelado incluido en el snapshot.
- Procesamiento de observaciones visuales mediante un VAE de vídeo incluido en el snapshot.
- Inferencia configurable mediante el archivo de configuración de inferencia incluido.
- Verificación de integridad de los pesos mediante sumas SHA-256.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de la evaluación HandsOn: descargar el snapshot, verificar la integridad con `sha256sum --check SHA256SUMS` y ejecutar la política dentro de la suite simulada oficial para obtener resultados comparables con los publicados por el autor.
- Investigación en políticas visuomotoras: usar el checkpoint como referencia o línea base para comparar nuevas políticas entrenadas en el mismo entorno HandsOn.
- Desarrollo de pipelines de robótica simulada: integrar el codificador de texto congelado y el VAE de vídeo en un entorno de simulación para generar acciones condicionadas por instrucciones.
- Validación de infraestructura de inferencia: emplear el snapshot (17,3 GB) para probar el despliegue de políticas robóticas con la librería `hwm` y comprobar requisitos de memoria y latencia.
- Auditoría de reproducibilidad: comprobar que los pesos descargados coinciden bit a bit con los publicados mediante el archivo `SHA256SUMS`.
- Formación y docencia: utilizar el snapshot como ejemplo práctico de distribución de políticas robóticas con componentes auxiliares (codificador de texto y VAE) en formato `safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 17,3 GB en disco, lo que da una cota inferior aproximada de memoria para cargar los pesos en precisión nativa, pero no se especifica el reparto entre política, codificador de texto y VAE.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica la librería `hwm` y la etiqueta `diffusers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son habituales para políticas robóticas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas para evaluación simulada HandsOn).

## Limitaciones y advertencias

- La model card no especifica la licencia, por lo que no se puede confirmar el uso comercial ni la redistribución de los pesos.
- No se documentan sesgos conocidos, pero al tratarse de una política entrenada en simulación, su transferencia a entornos reales no está garantizada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta el comportamiento de la política fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el codificador de texto está congelado y se desconoce su cobertura lingüística.
- El snapshot está orientado a la suite HandsOn; su uso fuera de ese entorno no está validado.
- La ausencia de documentación sobre arquitectura y entrenamiento dificulta la evaluación técnica y la reproducibilidad más allá de la verificación de integridad.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-HandsOn
