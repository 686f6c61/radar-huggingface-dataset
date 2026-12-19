# Haworthya/Karaoke-studio-ai-models

## Resumen

Karaoke Studio AI — pacotes de modelos es un repositorio de Hugging Face publicado por el usuario Haworthya que no contiene un modelo de lenguaje generativo, sino un conjunto de artefactos de inferencia (pesos en ONNX y GGML) que una aplicación Android de karaoke descarga una sola vez y ejecuta después de forma completamente offline en el dispositivo. El repositorio actúa como espejo de distribución versionado: cada paquete incluye un número de versión y un manifiesto con tamaños y hashes SHA-256 que el cliente verifica antes de activar los archivos.

Los paquetes cubren tres funciones: separación de voz y acompañamiento mediante dos modelos UVR MDX-NET (96,5 MB), reconocimiento de voz en portugués con un modelo cuantizado en ONNX (196,6 MB) y un paquete completo de inglés que combina CTC, Whisper en formato GGML y un par encoder-decoder de OPUS-MT (400,2 MB). La relevancia del repositorio es de tipo operativo y de privacidad: el audio del usuario nunca sale del teléfono, y la distribución se gestiona con actualizaciones atómicas y reversibles.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas más allá de los que sugieren los nombres de los paquetes. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de modelos ONNX y GGML: UVR MDX-NET, CTC, Whisper y OPUS-MT) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4F16 (paquete pt), Q5_1 (Whisper small en GGML), cuantizacion no especificada en los ONNX restantes |
| Idiomas soportados | Portugues (paquete pt) e ingles (paquete en); el paquete comun de separacion de voz es independiente del idioma |
| Licencia | No disponible como licencia unica del repositorio; segun la model card, componentes bajo Apache-2.0/MIT y pesos UVR sin LICENSE propio |
| Formato de pesos | ONNX (.onnx) y GGML (.bin); incluye opus-tokenizer.tsv y manifiesto JSON con SHA-256 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de ninguno de los modelos: no hay información sobre número de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones de arquitectura propias. Lo que sí describe la model card es la composición de los paquetes y su procedencia. El paquete común contiene dos modelos de separación de fuente UVR MDX-NET (`UVR_MDXNET_9482.onnx` y `UVR-MDX-NET-Voc_FT.onnx`), orientados a aislar la pista vocal. El paquete portugués contiene un único `model_q4f16.onnx`. El paquete inglés agrupa un modelo CTC (`ctc-en-960h.onnx`), un Whisper small cuantizado a q5_1 en GGML, y un par encoder/decoder de OPUS-MT junto con su vocabulario en TSV.

La innovación destacable no es algorítmica sino de ingeniería de distribución: cada paquete tiene número de versión, las versiones nuevas se publican sin borrar la anterior, el manifiesto apunta a la versión vigente y la aplicación solo sustituye archivos tras descargar y verificar tamaño y SHA-256. Si una versión nueva falla, el manifiesto revierte a la anterior y los clientes reciben de nuevo la versión estable. Todo el tráfico es GET HTTPS y la inferencia se ejecuta íntegramente en el dispositivo.

## Capacidades

- Separación de voz y acompañamiento musical (vocal/instrumental) mediante modelos UVR MDX-NET.
- Reconocimiento automático de voz en portugués con el paquete `pt`.
- Reconocimiento automático de voz en inglés con el paquete `en`, que combina CTC, Whisper small y OPUS-MT.
- Traducción automática encoder-decoder (OPUS-MT) dentro del paquete inglés.
- Ejecución 100% offline en Android tras la descarga inicial de los paquetes.
- Verificación de integridad de archivos por tamaño y SHA-256 antes de la activación.
- Actualización versionada y reversible de paquetes mediante manifiesto JSON.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Separación de pistas en karaoke móvil: la aplicación descarga una vez el paquete común (96,5 MB) y aplica los dos modelos UVR MDX-NET sobre la canción local para generar la pista instrumental y la vocal por separado, sin subir audio a ningún servidor.
- Reconocimiento de letra en portugués: el paquete `pt` (196,6 MB, cuantización Q4F16) permite transcribir la voz del usuario en el propio teléfono para compararla con la letra esperada y puntuar la interpretación.
- Reconocimiento y traducción en inglés: el paquete `en` (400,2 MB) combina Whisper small q5_1, CTC y OPUS-MT para transcribir canciones en inglés y traducir el resultado, todo en local.
- Distribución controlada de modelos en producción móvil: el manifiesto `manifesto-modelos-v1.json` con SHA-256 y versiones permite que la app verifique integridad y gestione actualizaciones sin intervención del usuario.
- Rollback ante regresiones: si un paquete nuevo degrada la calidad de la separación o de la transcripción, revertir el manifiesto a la versión anterior restaura el comportamiento en los clientes que descarguen después.
- Modo avión o conectividad intermitente: al descargarse los paquetes una sola vez, la app sigue funcionando sin red en ensayos, conciertos o entornos sin cobertura.
- Auditoría de privacidad: al no existir subida de audio, el repositorio sirve como evidencia verificable de que el tratamiento de datos ocurre en el dispositivo, útil en entornos educativos o con requisitos de protección de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los paquetes ocupan 96,5 MB (común), 196,6 MB (portugués) y 400,2 MB (inglés); el almacenamiento necesario en el dispositivo es la suma de los paquetes que se instalen.
- GPU recomendadas: no disponible; el destino declarado es Android, por lo que la inferencia se ejecuta en CPU/GPU móvil mediante ONNX Runtime y llama.cpp/GGML, sin requisitos de GPU de escritorio documentados.
- Cabe en GPU consumer: no aplica como requisito; los tamaños son compatibles con memoria de teléfono, no se documenta ejecución en A100, H100 ni RTX 4090.
- Opciones de despliegue: aplicación Android propietaria del autor con verificación SHA-256; los formatos ONNX y GGML son compatibles con ONNX Runtime y llama.cpp, aunque no se documenta un servidor de inferencia (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karaoke Studio AI — pacotes de modelos | Paquetes de inferencia (UVR, CTC, Whisper, OPUS-MT) | 96,5 MB / 196,6 MB / 400,2 MB | No disponible | Mixta (Apache-2.0/MIT y UVR sin LICENSE propio) | Hugging Face, 0 descargas |
| Whisper small (OpenAI) | ASR encoder-decoder | ~461 MB en fp32; ~190 MB en q5_1 | 30 s por ventana | MIT | Amplia, multiples formatos |
| UVR MDX-NET (Ultimate Vocal Remover) | Separacion de fuente | Decenas de MB por checkpoint | No aplica | Codigo MIT, pesos sin LICENSE propio | Repositorios UVR y espejos |
| OPUS-MT (Helsinki-NLP) | Traduccion encoder-decoder | Variable por par de idiomas | No disponible | Apache-2.0 | Hugging Face, amplia |

La comparativa se limita a los componentes identificados en la model card; el repositorio no publica métricas que permitan comparar calidad frente a esos modelos originales.

## Limitaciones y advertencias

- El repositorio no es un modelo único: agrupa artefactos de terceros reconvertidos, por lo que la calidad depende de cada componente y no de un entrenamiento propio documentado.
- La model card advierte de que las conversiones de CTC inglés y OPUS-MT proceden de fuentes Apache-2.0 y que la reconversión con prueba de equivalencia está "en el plan antes de distribución amplia", lo que implica que la equivalencia numérica no está demostrada.
- Los pesos UVR no tienen LICENSE propio; la model card indica que el código es MIT con petición de crédito y que la app prefiere descargarlos de la fuente original cuando es posible. Esto supone un riesgo de licencia para redistribución comercial.
- No hay licencia declarada a nivel de repositorio en Hugging Face, lo que dificulta determinar los términos de uso.
- Cobertura lingüística limitada a portugués e inglés según los paquetes publicados; no se documentan otros idiomas.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez de ninguno de los componentes.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creación registrada es 2026-12-19, por lo que no hay evidencia pública de uso ni de validación por terceros.
- La gestión de versiones depende de un manifiesto externo; si el manifiesto se actualiza incorrectamente, los clientes podrían recibir paquetes no deseados hasta que se revierta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Haworthya/Karaoke-studio-ai-models
- Manifiesto de modelos (referenciado en la model card): `manifesto-modelos-v1.json` dentro del repositorio
- Guía de mantenimiento (referenciada): `MANUTENCAO.md` dentro del repositorio
- Créditos y licencias (referenciado): `CREDITOS-E-LICENCAS.md` dentro del repositorio
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de código) en la información disponible.
