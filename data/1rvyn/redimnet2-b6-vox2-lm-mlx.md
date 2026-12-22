# 1rvyn/ReDimNet2-B6-Vox2-LM-MLX

## Resumen

ReDimNet2-B6-Vox2-LM-MLX es una conversión a formato MLX del modelo de verificación de hablante ReDimNet2 B6 publicado por Palabra.ai, entrenado sobre VoxCeleb2 y ajustado con large-margin fine-tuning. No es un modelo generativo: es un encoder de voz que transforma un fragmento de audio mono a 16 kHz en un vector unitario de 192 dimensiones, pensado para comparar locutores mediante similitud coseno.

El modelo cuenta con 12.656.418 parámetros en pesos FP32 y se distribuye como safetensors con pesos de convolución en formato channels-last, únicamente con parámetros de inferencia. Su relevancia radica en que permite ejecutar verificación biométrica de voz de forma local en Apple silicon mediante la librería mlx-speakers, sin depender de servicios en la nube, con licencia MIT y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para embeddings de hablante (ReDimNet2) |
| Parametros totales | 12.656.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; ventana no especificada) |
| Tipos de cuantizacion | FP32 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, channels-last) |

## Arquitectura y entrenamiento

ReDimNet2 es una arquitectura convolucional orientada a la extracción de embeddings de hablante, no un transformer ni un modelo MoE. La variante B6 corresponde a un tamaño concreto de la familia ReDimNet2 de Palabra.ai. El modelo original (`b6-vox2-lm.pt`) se entrenó sobre audio de desarrollo de VoxCeleb2 con un ajuste posterior de tipo large-margin, técnica habitual en verificación de hablante para separar mejor las clases de locutor en el espacio de embeddings.

La conversión a MLX no añade entrenamiento: se limita a transferir los pesos a FP32 en safetensors con disposición channels-last y a conservar solo los parámetros necesarios para inferencia. La salida es un vector unitario de 192 dimensiones, normalizado para permitir comparación directa por similitud coseno entre dos audios.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificación de hablante (misma persona o distinta) mediante comparación coseno de dos embeddings.
- Identificación de hablante frente a un conjunto de embeddings de referencia.
- Ejecución local en Apple silicon a través de mlx-speakers.
- Inferencia sin necesidad de GPU dedicada, al usar el backend MLX.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües de texto.

## Casos de uso

- Control de acceso por voz en aplicaciones locales: el modelo genera un embedding del audio capturado y lo compara por similitud coseno con el embedding de referencia del usuario, con umbral calibrado sobre grabaciones propias.
- Autenticación en dispositivos Apple: al ejecutarse con MLX, puede integrarse en apps de macOS o iOS que necesiten verificación biométrica sin enviar audio a la nube.
- Diarización asistida de reuniones: combinando los embeddings de segmentos con clustering (por ejemplo, k-means o agglomerative) se agrupan fragmentos por locutor para etiquetar transcripciones.
- Detección de suplantación en atención telefónica: se compara la voz entrante con el embedding registrado del cliente para marcar posibles fraudes antes de operaciones sensibles.
- Indexación y búsqueda de archivos de audio: generando un embedding por fragmento se puede construir un índice vectorial para localizar intervenciones de un mismo locutor en un archivo histórico.
- Verificación en pipelines de datos de voz: filtrar grabaciones de un corpus para asegurar que cada clip pertenece al locutor declarado antes de usarlo en entrenamiento.
- Control de calidad en locuciones: comprobar que todas las tomas de un mismo actor o hablante provienen de la misma persona en producciones de doblaje o audiolibros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 12,6 millones de parámetros en FP32, lo que supone aproximadamente 50 MB de pesos; la memoria de trabajo es mínima y cabe holgadamente en cualquier equipo.
- GPU recomendadas: al estar en formato MLX, está orientado a Apple silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en hardware consumer: sí, en cualquier Mac con chip Apple silicon e incluso en CPU, dado el reducido tamaño.
- Opciones de despliegue: mlx-speakers sobre Apple silicon; los pesos pueden usarse con una implementación MLX compatible propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2-B6-Vox2-LM-MLX | 12,6 M | no disponible | no disponible | MIT | Hugging Face (MLX) |
| ReDimNet2 B6 original (Palabra.ai) | no disponible | no disponible | no disponible | no disponible | GitHub releases (PyTorch) |
| ECAPA-TDNN (SpeechBrain) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face / SpeechBrain |
| WavLM-based speaker models | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Un score de similitud por sí solo no establece identidad: el autor recomienda calibrar umbrales sobre grabaciones propias y usar únicamente voz con consentimiento.
- El modelo está pensado para audio mono a 16 kHz; otras frecuencias de muestreo o canales requieren remuestreo y conversión previos.
- No se documentan sesgos por idioma, acento, edad o género; al entrenarse sobre VoxCeleb2, el rendimiento puede degradarse fuera de las condiciones de ese corpus.
- La licencia MIT permite uso comercial, pero el uso biométrico de voz está sujeto a normativa de protección de datos (RGPD en la UE), que exige base legal y consentimiento explícito.
- La conversión MLX no ha sido validada con benchmarks publicados; el rendimiento puede diferir del modelo original en PyTorch.
- No es un modelo generativo: no produce texto ni transcripciones, solo embeddings.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/1rvyn/ReDimNet2-B6-Vox2-LM-MLX
- Repositorio mlx-speakers: https://github.com/1rvyn/mlx-speakers
- Release original ReDimNet2 B6 (Palabra.ai): https://github.com/PalabraAI/redimnet2/releases/tag/v1.0.0
