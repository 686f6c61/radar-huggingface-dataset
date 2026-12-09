# Itswolfhere/ridesaathi-offline-models

## Resumen

Ridesaathi offline models es un repositorio de modelos ONNX cuantizados a int8, preparado por el usuario Itswolfhere para su uso en la aplicación web RideSaathi mediante onnxruntime-web. No se trata de un modelo entrenado desde cero, sino de un paquete de conversiones de modelos abiertos de AI4Bharat y NVIDIA orientados a traducción automática y reconocimiento automático del habla (ASR) en lenguas índicas, con el objetivo de ejecutarse completamente en el dispositivo (offline) sin depender de servicios en la nube.

El repositorio agrupa cinco componentes: tres variantes destiladas de IndicTrans2 (indic-indic de 320M, en-indic de 200M e indic-en de 200M), el encoder IndicConformer de 600M con decodificador CTC para ASR multilingüe índico, y una rama CTC del modelo Parakeet TDT-CTC 110M de NVIDIA para inglés, exportada mediante sherpa-onnx. Todos los pesos originales son de licencia MIT salvo Parakeet, que es CC-BY-4.0, de ahí la licencia mixta del conjunto.

La relevancia actual del repositorio es práctica: demuestra un patrón de despliegue de traducción y transcripción de voz para lenguas del subcontinente indio en navegador, con cuantización int8 para reducir el tamaño (1,6 GB de repo) y manifiestos con sumas SHA-256 para verificar la integridad de los ficheros. No se ha publicado información sobre arquitectura interna, número de parámetros activos ni contexto en la model card, más allá de los nombres y tamaños de los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los originales son transformer encoder-decoder para traducción y Conformer/CTC para ASR; el repo solo distribuye conversiones ONNX int8) |
| Parametros totales | 320M (IndicTrans2 indic-indic dist), 200M (IndicTrans2 en-indic dist), 200M (IndicTrans2 indic-en dist), 600M (IndicConformer), 110M (Parakeet TDT-CTC) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Lenguas índicas (IndicTrans2 e IndicConformer) e inglés (Parakeet); lista concreta no disponible |
| Licencia | Mixta MIT y CC-BY-4.0 (MIT para los modelos de AI4Bharat, CC-BY-4.0 para Parakeet) |
| Formato de pesos | ONNX int8, con manifest.json por carpeta (tamaños y SHA-256) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: son copias convertidas a ONNX y cuantizadas a int8 de modelos abiertos ya existentes. La model card indica explícitamente que "nothing was retrained" y que los scripts de conversión se encuentran en las rutas `tools/offline-mt` y `tools/offline-stt` del repositorio RideSaathi. Por tanto, las características de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) corresponden a los modelos originales y no se detallan en la información disponible.

Los componentes de traducción son las variantes destiladas de IndicTrans2 de AI4Bharat, un sistema encoder-decoder transformer especializado en traducción entre lenguas índicas y desde/hacia inglés. Los componentes de ASR son IndicConformer 600M multilingüe con decodificador CTC y la rama CTC de Parakeet TDT-CTC 110M de NVIDIA para inglés, exportada por sherpa-onnx. La innovación técnica del paquete es la propia cadena de conversión y cuantización para onnxruntime-web, que permite inferencia en el navegador con verificación de integridad mediante SHA-256.

## Capacidades

- Traducción automática entre lenguas índicas (IndicTrans2 indic-indic 320M).
- Traducción de inglés a lenguas índicas (IndicTrans2 en-indic 200M).
- Traducción de lenguas índicas a inglés (IndicTrans2 indic-en 200M).
- Reconocimiento automático del habla multilingüe índico con encoder IndicConformer 600M y decodificador CTC.
- Reconocimiento automático del habla en inglés con la rama CTC de Parakeet TDT-CTC 110M.
- Ejecución completamente offline en el dispositivo mediante onnxruntime-web.
- Verificación de integridad de los ficheros mediante manifiestos con sumas SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.

## Casos de uso

- Traducción en navegador sin conexión: la app RideSaathi puede cargar los modelos IndicTrans2 int8 vía onnxruntime-web y traducir texto entre lenguas índicas o desde/hacia inglés sin enviar datos a un servidor, útil en zonas con conectividad limitada.
- Transcripción de voz local para atención al usuario: el encoder IndicConformer con decodificador CTC permite convertir audio del usuario en texto dentro del dispositivo, reduciendo la exposición de datos personales.
- Asistencia a conductores o viajeros multilingües: combinando ASR índico y traducción, la app puede transcribir una frase hablada en una lengua índica y mostrarla traducida al inglés o a otra lengua índica.
- Dictado y notas de voz offline: el pipeline ASR + traducción permite dictar en una lengua índica y obtener el texto en otra sin conexión, por ejemplo en entornos rurales.
- Subtitulado local de audio en inglés: la rama Parakeet TDT-CTC 110M puede transcribir audio en inglés en el navegador para generar subtítulos sin servicio externo.
- Prototipado de aplicaciones web de traducción y voz: los manifiestos con SHA-256 y la estructura por carpetas facilitan integrar los modelos en demos o pruebas de concepto con onnxruntime-web.
- Distribución de modelos para investigación en lenguas índicas: el paquete sirve como referencia de conversión y cuantización int8 de IndicTrans2 e IndicConformer para experimentos de despliegue en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 1,6 GB en total; cada carpeta contiene su propio manifest.json con tamaños por fichero, por lo que la VRAM/RAM necesaria depende del componente cargado.
- Al estar pensado para onnxruntime-web, el destino principal es CPU del navegador; no se especifican requisitos de GPU.
- Modelos de 110M a 600M parámetros en int8: el componente más grande (IndicConformer 600M) requiere del orden de cientos de MB de memoria en int8, aunque no se detalla cifra exacta en la información disponible.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el diseño apunta a ejecución en CPU/navegador.
- Opciones de despliegue: onnxruntime-web (principal); también podría usarse ONNX Runtime en servidor, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ridesaathi offline models (este repo) | 110M–600M según componente | No disponible | Mixta MIT / CC-BY-4.0 | ONNX int8 | Hugging Face, 0 descargas |
| AI4Bharat IndicTrans2 (original) | 200M y 320M destilados | No disponible | MIT | PyTorch/safetensors | Hugging Face |
| AI4Bharat IndicConformer 600M (original) | 600M | No disponible | MIT | PyTorch | Hugging Face |
| NVIDIA Parakeet TDT-CTC 110M (original) | 110M | No disponible | CC-BY-4.0 | NeMo | NGC |

La comparativa se limita a los modelos originales de los que deriva el paquete, ya que no se dispone de datos de rendimiento ni de alternativas equivalentes empaquetadas para navegador en la información proporcionada.

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos, datos de entrenamiento ni evaluación de calidad; los riesgos de sesgo heredan los de los modelos originales de AI4Bharat y NVIDIA.
- Riesgo de alucinación y errores de traducción propio de modelos de traducción automática, sin métricas publicadas en este repositorio.
- La lista concreta de idiomas soportados no está disponible; solo se indica "indic" e inglés.
- Licencia mixta: los componentes de AI4Bharat son MIT, pero Parakeet es CC-BY-4.0, lo que exige atribución y puede imponer condiciones adicionales para uso comercial; conviene revisar cada licencia antes de producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en fechas muy próximas (2026-12-09), por lo que no hay evidencia de uso en producción ni de mantenimiento.
- Al ser conversiones int8 sin reentrenamiento, la precisión puede degradarse respecto a los originales en fp32/fp16; no se documenta la pérdida de calidad.
- No se documentan requisitos de contexto, latencia ni límites de tamaño de entrada para onnxruntime-web.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Itswolfhere/ridesaathi-offline-models
- AI4Bharat IndicTrans2 Indic-Indic distilled 320M: https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
- AI4Bharat IndicTrans2 En-Indic distilled 200M: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- AI4Bharat IndicTrans2 Indic-En distilled 200M: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- AI4Bharat IndicConformer 600M multilingual: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- NVIDIA Parakeet TDT-CTC 110M (NGC): https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/parakeet-tdt_ctc-110m
- sherpa-onnx (exportación de la rama CTC): https://github.com/k2-fsa/sherpa-onnx
