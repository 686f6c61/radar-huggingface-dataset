# hardwareai/telar-partes

## Resumen

Telar Partes es un repositorio de distribución de artefactos de inferencia para la aplicación Telar, desarrollada por HardwareAI. No se trata de un modelo entrenado por el autor del repositorio, sino de un paquete que agrupa los pesos y herramientas que la app descarga e instala localmente: un modelo de chat en formato GGUF (Telar Trenza), un modelo de dictado y conversación por voz, un modelo de visión para lectura de imágenes y PDF escaneados, un modelo para teléfono y un archivo comprimido con el toolchain de compilación de firmware para ESP32.

El peso principal es `trenza-1-Q4_K_M.gguf`, un modelo de chat cuantizado a Q4_K_M que ocupa 5,0 GB y se distribuye bajo licencia Apache-2.0. El repositorio declara 8.190.735.360 parámetros totales en safetensors, lo que sitúa el modelo base en la categoría de 8B, aunque la model card no detalla la arquitectura ni el proceso de entrenamiento de ese modelo.

La relevancia de este repositorio es operativa: la app Telar verifica cada archivo con su huella SHA-256 antes de instalarlo, de modo que el usuario no necesita una memoria USB ni descargas manuales. El repositorio funciona como CDN curado con verificación de integridad, y su interés técnico está en la orquestación de varios modelos pequeños especializados (chat, voz, visión, móvil) más un toolchain de compilación, no en un único modelo monolítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo de chat se distribuye como GGUF Q4_K_M; no se detalla la arquitectura del transformer subyacente) |
| Parametros totales | 8.190.735.360 (dato de safetensors del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (para `trenza-1-Q4_K_M.gguf`); el resto de artefactos sin cuantización declarada |
| Idiomas soportados | no disponible |
| Licencia | varias: Apache-2.0 (chat y visión), MIT (dictado y teléfono), GPL-3.0 y otras (aguja.zip) |
| Formato de pesos | GGUF (chat); safetensors declarado en metadatos del repo; otros formatos sin especificar para dictado, visión y teléfono |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo de chat más allá de su empaquetado en GGUF con cuantización Q4_K_M. El repositorio declara 8.190.735.360 parámetros totales, cifra compatible con un transformer denso de escala 8B, pero la model card no confirma familia, número de capas, dimensión oculta ni tipo de atención. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste por RLHF o DPO.

El componente técnico destacable no es el entrenamiento sino la cadena de distribución: cada carpeta del repositorio incluye un archivo `SHA256SUMS.txt` y la app valida la huella SHA-256 de cada archivo antes de instalarlo. El paquete `aguja.zip` incorpora arduino-cli y el core de ESP32 para compilar firmware localmente, lo que convierte al repositorio en un entorno de herramientas autocontenido más que en una colección de pesos aislada.

## Capacidades

- Generación de texto conversacional mediante Telar Trenza en formato GGUF, orientado a chat local.
- Dictado y conversación por voz mediante el modelo de la carpeta `dictado/` (190 MB).
- Lectura de imágenes, incluidas fotos y PDF escaneados, mediante el modelo de la carpeta `vision/` (3,0 GB).
- Ejecución en teléfono mediante el modelo de la carpeta `telefono/` (2,5 GB), con licencia MIT y aviso de phi-4-mini.
- Compilación de firmware para ESP32 mediante `aguja.zip`, que incluye arduino-cli y el core esp32.
- Verificación de integridad de cada artefacto mediante SHA-256 antes de la instalación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think), visión o audio integrados en el modelo de chat: no disponible.

## Casos de uso

- Asistente de chat local sin conexión: la app descarga `trenza-1-Q4_K_M.gguf` (5,0 GB) y lo ejecuta en el equipo del usuario, con verificación SHA-256 previa para garantizar que el binario instalado es el publicado.
- Dictado por voz en escritorio: el modelo de `dictado/` (190 MB) permite transcribir voz a texto y mantener conversación hablada en local, adecuado para equipos con recursos limitados.
- Digitalización de documentos escaneados: el modelo de `vision/` (3,0 GB) procesa fotos y PDF escaneados para extraer su contenido, útil en flujos de archivo y gestión documental.
- Asistente en teléfono: el modelo de `telefono/` (2,5 GB) se copia al dispositivo móvil para inferencia local, pensado para escenarios sin conectividad o con requisitos de privacidad.
- Desarrollo de firmware para ESP32: `aguja.zip` permite compilar sketches y firmware con arduino-cli y el core esp32 sin instalar el toolchain por separado, integrable en un flujo de prototipado de hardware.
- Despliegue reproducible en aulas o laboratorios: al agrupar todos los artefactos con sumas de verificación, el repositorio sirve para aprovisionar varios equipos de forma idéntica sin depender de descargas manuales ni memorias USB.
- Distribución de modelos en entornos con red restringida: la app selecciona qué bajar y valida cada archivo, lo que simplifica la instalación en máquinas sin acceso directo a los repositorios originales de cada modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo de chat: el archivo Q4_K_M ocupa 5,0 GB en disco; la VRAM necesaria para cargarlo completo ronda esos 5,0 GB más overhead de contexto, aunque no se publica una cifra oficial.
- Modelo de visión: 3,0 GB de pesos, por lo que requiere al menos ese espacio en disco y VRAM/RAM equivalente para carga completa.
- Modelo de teléfono: 2,5 GB, dimensionado para ejecución en dispositivo móvil.
- Modelo de dictado: 190 MB, apto para equipos con recursos muy limitados.
- GPU recomendadas: no disponible. Por tamaño, el modelo de chat Q4_K_M es candidato a GPU de consumo con 8 GB o más de VRAM, pero no hay confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí para el modelo de chat en Q4_K_M y para dictado; visión y teléfono dependen del backend, sin datos oficiales.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y derivados como Ollama; vLLM y TGI no se mencionan. El repositorio se marca como `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica la familia del modelo de chat ni ofrece puntos de comparación con alternativas de la misma categoría. El único modelo nominado explícitamente es phi-4-mini, citado en la licencia del artefacto de teléfono, pero sin datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por HardwareAI: agrupa artefactos de terceros con licencias distintas, por lo que los términos de uso dependen de cada carpeta.
- La licencia es "other" con licencias dispares: Apache-2.0 para chat y visión, MIT para dictado y teléfono, GPL-3.0 y otras para `aguja.zip`. El uso comercial debe revisarse archivo por archivo.
- `aguja.zip` incluye componentes GPL-3.0; su redistribución o integración en productos derivados puede arrastrar obligaciones de copyleft.
- No se documentan sesgos, riesgo de alucinación ni evaluación de seguridad del modelo de chat.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar un comportamiento multilingüe o conversaciones de contexto largo.
- El modelo de chat se distribuye únicamente en Q4_K_M; no hay variantes de mayor o menor precisión publicadas en este repositorio.
- El repositorio tiene 470 descargas y 0 likes, con actualización reciente pero sin comunidad consolidada; la ausencia de benchmarks impide validar su calidad frente a alternativas.
- El pipeline no está declarado, por lo que la integración automática con herramientas que dependen de ese campo puede fallar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hardwareai/telar-partes
- Licencia del repositorio: https://huggingface.co/hardwareai/telar-partes/blob/main/LICENSE
- Avisos del modelo de chat: https://huggingface.co/hardwareai/telar-partes/blob/main/NOTICE.md
- Licencia del modelo de teléfono: https://huggingface.co/hardwareai/telar-partes/blob/main/telefono/LICENSE-phi-4-mini.txt
