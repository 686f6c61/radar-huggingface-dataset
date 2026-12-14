# kyraoki/chrome-extension-addons

## Resumen

`kyraoki/chrome-extension-addons` no es un modelo de lenguaje, sino un repositorio de pesos en formato ONNX/binario pensado para que extensiones de Chrome descarguen "add-ons" bajo demanda y ejecuten inferencia en el dispositivo del usuario. El repositorio lo mantiene el usuario `kyraoki` y su contenido actual se reduce a un único add-on: los pesos del modelo de reescalado de imagen Real-ESRGAN `realesr-general-x4v3` (variante SRVGGNetCompact), almacenados en float16 little-endian.

La relevancia del repositorio es de infraestructura más que de modelado: propone un patrón de distribución versionado por commit hash con verificación SHA-256 de cada fichero, de modo que actualizar una carpeta no rompe una release existente de la extensión. El tamaño total del repositorio es de 0,2 GB y el fichero principal ocupa 2.426.592 bytes.

Al no tratarse de un LLM, no hay parámetros de lenguaje, ventana de contexto ni capacidades de generación de texto que reportar; las secciones siguientes reflejan esa naturaleza y marcan como "no disponible" todo lo que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SRVGGNetCompact (Real-ESRGAN `realesr-general-x4v3`): 64 features, 32 bloques, factor de escala x4 |
| Parametros totales | 1.213.296 valores en float16 (2.426.592 bytes); equivalente a ~1,2 M parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Float16 little-endian; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | BSD-3-Clause (Real-ESRGAN, Copyright (c) 2021 Xintao Wang); la etiqueta del repo es `other` con `license_name: per-folder` |
| Formato de pesos | Binario float16 little-endian en el orden del state-dict del checkpoint (etiqueta `onnx` en el repo, aunque el fichero descrito es `.bin`) |

## Arquitectura y entrenamiento

El único add-on incluido son los pesos oficiales de Real-ESRGAN `realesr-general-x4v3` y `realesr-general-wdn-x4v3`, mezclados con denoise 0,5 (el mecanismo DNI de Real-ESRGAN). La red es una SRVGGNetCompact con 64 canales de características, 32 bloques convolucionales y factor de ampliación x4. Los pesos se almacenan como float16 little-endian siguiendo el orden del state-dict del checkpoint original, con 1.213.296 valores.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento, el número de pasos, ni si hubo etapas de ajuste adicionales más allá de la mezcla de los dos checkpoints oficiales. El origen de los pesos es la release v0.2.5.0 del repositorio GitHub de Real-ESRGAN.

## Capacidades

- Reescalado de imagen x4 (superresolución) sobre imágenes de entrada, con reducción de ruido configurable mediante la mezcla DNI (denoise 0,5 en este caso).
- Ejecución completamente en el dispositivo del usuario (on-device), sin envío de datos a servidor, según describe la model card.
- Distribución por add-ons descargables bajo demanda por extensiones de Chrome, con URL versionada por commit hash.
- Verificación de integridad por SHA-256 de cada fichero descargado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión semántica, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Mejora de imágenes en el navegador: una extensión de Chrome descarga el add-on `enhance/` y aplica el upscaler x4 localmente sobre capturas o imágenes de la página, sin subir contenido a ningún servidor.
- Privacidad en tratamiento de imágenes: al ejecutarse on-device, es adecuado para usuarios que no quieren enviar fotografías a servicios en la nube; el modelo procesa la imagen íntegramente en el cliente.
- Distribución de pesos por add-ons versionados: el patrón de URL con commit hash y verificación SHA-256 permite publicar actualizaciones del upscaler sin romper versiones ya desplegadas de la extensión.
- Restauración de imágenes de baja resolución en herramientas de edición web: el factor x4 y el denoise 0,5 son adecuados para escalar miniaturas o imágenes comprimidas antes de mostrarlas a mayor tamaño.
- Pipeline de verificación de integridad en clientes: los consumidores pueden fijar el commit y comprobar el SHA-256 de `realesr-general-x4v3-dn05.f16.bin` antes de cargarlo, lo que encaja en flujos de despliegue con requisitos de cadena de suministro.
- Prototipado de extensiones con inferencia local: sirve como ejemplo de referencia para integrar modelos pequeños (≈1,2 M parámetros, 2,4 MB) en extensiones de navegador con descarga diferida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 2,4 MB en float16, por lo que la huella de memoria es muy reducida y compatible con ejecución en CPU.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en el navegador del usuario, no se especifican GPU concretas.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (≈1,2 M parámetros); no se detallan modelos concretos.
- Opciones de despliegue: ejecución on-device dentro de una extensión de Chrome; el repo está etiquetado como `onnx`, aunque el fichero descrito es un binario float16 en orden de state-dict. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kyraoki/chrome-extension-addons` (Real-ESRGAN x4v3, DNI 0,5) | Upscaler de imagen (SRVGGNetCompact) | ~1,2 M | x4 | BSD-3-Clause (por carpeta) | Hugging Face, repo de 0,2 GB |
| Real-ESRGAN `realesr-general-x4v3` oficial | Upscaler de imagen | ~1,2 M | x4 | BSD-3-Clause | Release v0.2.5.0 en GitHub |
| Real-ESRGAN `realesr-general-wdn-x4v3` oficial | Upscaler de imagen | ~1,2 M | x4 | BSD-3-Clause | Release v0.2.5.0 en GitHub |
| Otros upscalers (p. ej. ESRGAN, SwinIR) | Upscaler de imagen | No disponible | Variable | No disponible | No disponible |

La comparativa se limita a las variantes oficiales de Real-ESRGAN citadas en la model card; no se dispone de datos de rendimiento para comparar numéricamente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier evaluación como LLM carece de sentido.
- La licencia del repositorio se declara como `other` con `license_name: per-folder`; la carpeta `enhance/` hereda BSD-3-Clause, pero el resto de futuras carpetas podría tener licencias distintas, por lo que hay que revisar cada add-on antes de uso comercial.
- La licencia BSD-3-Clause exige conservar el aviso de copyright y la cláusula de no promoción del nombre del titular; es compatible con uso comercial si se cumplen esas condiciones.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el upscaler puede introducir artefactos o detalles inexistentes al reconstruir imágenes de muy baja calidad.
- El repositorio se actualiza por commit hash; consumir la rama principal sin fijar commit puede romper la verificación SHA-256 esperada por el cliente.
- El tamaño del repo (0,2 GB) y las descargas/likes (0) indican un proyecto reciente y sin tracción documentada; no hay evidencia de validación externa.
- No se documentan idiomas ni sesgos; al ser un modelo de imagen, las consideraciones de sesgo se refieren a posibles sesgos en los datos de entrenamiento de Real-ESRGAN, no detallados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyraoki/chrome-extension-addons
- Release oficial de Real-ESRGAN v0.2.5.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0
- Repositorio GitHub de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
