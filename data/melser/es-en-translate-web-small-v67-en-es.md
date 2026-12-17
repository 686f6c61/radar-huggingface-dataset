# melser/es-en-translate-web-small-v67-en-es

## Resumen

`melser/es-en-translate-web-small-v67-en-es` es un artefacto ONNX cuantizado en formato q8, empaquetado para su ejecución en navegador mediante Transformers.js. Deriva de un modelo Marian de traducción automática neuronal (familia encoder-decoder de Helsinki-NLP), especializado en la dirección inglés a español, aunque el nombre del repositorio indica el par es-en. El autor, `melser`, lo publica como runtime web y no como checkpoint PyTorch original.

El repositorio está pensado para integrarse en la aplicación `nglmercer/es-en-translate`, donde un service worker descomprime de forma transparente los ficheros `.onnx.gz`. El tamaño total del repo es de 0,2 GB, lo que lo hace viable para descarga y ejecución en cliente. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

Su relevancia radica en que ofrece traducción neuronal de calidad en el navegador sin depender de servidores externos, algo útil para aplicaciones con requisitos de privacidad o entornos sin conectividad garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (ONNX cuantizado a 8 bits) |
| Idiomas soportados | inglés y español (según nombre del repo y descripción) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ficheros `.onnx.gz` comprimidos con gzip) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal desarrollado originalmente por el grupo de investigación de Helsinki (Helsinki-NLP). Esta arquitectura usa atención completa en encoder y decoder, con vocabulario compartido mediante SentencePiece o BPE según la variante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste fino con RLHF o DPO. El modelo card indica explícitamente que este repositorio es un artefacto de runtime web y no el checkpoint PyTorch original, por lo que los detalles de entrenamiento deben consultarse en el modelo base del que deriva (no referenciado en la información disponible).

La innovación técnica destacable es el formato de distribución: los ficheros ONNX se almacenan comprimidos con gzip y se descomprimen en tiempo de ejecución mediante un service worker, lo que reduce el tamaño de transferencia en el navegador. El repositorio incluye un fichero `web-model.json` con hashes y resultados de verificación de los pesos ONNX.

## Capacidades

- Traducción automática de texto entre inglés y español.
- Ejecución en navegador mediante Transformers.js sin backend servidor.
- Inferencia offline una vez descargado el modelo (el service worker gestiona la caché).
- Integración con la pipeline `translation` de Transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Traducción en el navegador para aplicaciones web: el modelo se carga vía Transformers.js y permite traducir texto introducido por el usuario sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Extensión de navegador para lectura bilingüe: puede traducir párrafos seleccionados de páginas en inglés al español en local, aprovechando el formato ONNX q8 para mantener un tamaño de descarga reducido.
- Soporte multilingüe en formularios y chats: integrado en una SPA, traduce mensajes entrantes o salientes en tiempo real con latencia baja al ejecutarse en el cliente.
- Herramientas de accesibilidad: traducción de contenido web para usuarios hispanohablantes sin depender de APIs externas, útil en entornos con conectividad limitada.
- Prototipado de pipelines de traducción: al ser un artefacto ONNX pequeño, sirve para validar integraciones con Transformers.js antes de escalar a modelos mayores.
- Aplicaciones de escritorio empaquetadas con Electron o Tauri: el modelo puede incluirse como recurso local para traducción offline dentro de la aplicación.
- Evaluación comparativa de cuantización: el formato q8 permite medir el impacto de la cuantización en calidad de traducción frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,2 GB en disco, por lo que la huella en memoria es reducida (del orden de cientos de MB en q8).
- GPU recomendadas: no aplica de forma estricta; el modelo está pensado para ejecutarse en CPU vía WebAssembly/WebGPU en el navegador.
- Cabe en cualquier GPU consumer e incluso en CPU de portátiles y móviles modernos.
- Opciones de despliegue: Transformers.js en navegador (principal), ONNX Runtime en Node.js o Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| melser/es-en-translate-web-small-v67-en-es | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX q8) |
| Helsinki-NLP/opus-mt-en-es | ~77M (aprox., familia Marian) | ~512 tokens (aprox.) | CC-BY 4.0 | Hugging Face (PyTorch) |
| Helsinki-NLP/opus-mt-es-en | ~77M (aprox., familia Marian) | ~512 tokens (aprox.) | CC-BY 4.0 | Hugging Face (PyTorch) |

La comparativa con los modelos originales de Helsinki-NLP es aproximada: este repositorio es un artefacto derivado y cuantizado, por lo que su rendimiento puede diferir del checkpoint original. No se dispone de datos de benchmarks para confirmar equivalencia.

## Limitaciones y advertencias

- Es un artefacto de runtime web, no el checkpoint original: no debe usarse como referencia para reproducir resultados de entrenamiento.
- La cuantización q8 puede introducir degradación leve en la calidad de traducción frente al modelo en precisión completa; no se han publicado métricas que lo cuantifiquen.
- La longitud de contexto no está documentada; los modelos Marian suelen limitarse a secuencias de unos 512 tokens, por lo que textos largos deben dividirse en fragmentos.
- El nombre del repositorio indica `en-es`, pero el identificador incluye `es-en`; conviene verificar la dirección real de traducción antes de integrarlo en producción.
- No se documentan sesgos específicos, pero al derivar de un modelo de traducción entrenado con corpus web, es esperable cierto sesgo de dominio y posibles errores en terminología especializada.
- Riesgo de alucinación bajo en traducción, pero pueden aparecer omisiones o repeticiones en frases largas o ambiguas.
- La licencia Apache 2.0 permite uso comercial; sin embargo, el modelo base del que deriva puede tener otra licencia (los Marian de Helsinki-NLP suelen ser CC-BY 4.0), por lo que conviene revisar la licencia del checkpoint original antes de uso comercial.
- El modelo depende de un service worker para descomprimir los `.onnx.gz`; en entornos sin soporte de service workers (algunos WebViews) la integración requerirá adaptaciones.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-web-small-v67-en-es
- Repositorio de integración: https://github.com/nglmercer/es-en-translate
- Documentación del runtime web: https://github.com/nglmercer/es-en-translate/blob/main/docs/web-runtime.md
