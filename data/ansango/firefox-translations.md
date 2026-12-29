# ansango/firefox-translations

## Resumen

`ansango/firefox-translations` es un espejo byte a byte de los modelos oficiales de Firefox Translations (Bergamot / Marian NMT) publicados por Mozilla en su registro de producción. El repositorio empaqueta 104 pares de idiomas con dirección hacia y desde el inglés, orientados a traducción neuronal automática (NMT) ejecutada en cliente mediante WebAssembly, sin conexión a red. El autor del espejo es `ansango`, y el modelo está pensado para alimentar clientes de navegador y WebView como `@ansango/translate`.

La relevancia de este espejo radica en que ofrece los pesos sin comprimir y verificados con SHA-256 contra el registro de Mozilla, lo que permite usar y auditar los modelos fuera del flujo de distribución habitual de Firefox. Todos los pares son inglés-como-pivote: un archivo `base-memory` de 30,1 MB o uno `tiny` de 16,3 MB por dirección. El repositorio completo ocupa 3,1 GB, lo que concuerda con la suma de 104 pares de ese tamaño.

La arquitectura subyacente es Marian NMT, un transformer encoder-decoder de traducción, con licencia MPL-2.0. El espejo no publica parámetros, longitud de contexto ni datos de entrenamiento en su model card; está orientado a inferencia determinista y ligera, no a generación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder); variantes `base-memory` y `tiny` de Bergamot |
| Parametros totales | No disponible (no se publican cifras de parametros en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen sin comprimir (16,3 MB `tiny`, 30,1 MB `base-memory`) |
| Idiomas soportados | 104 pares de idiomas hacia y desde el inglés (p. ej. `es-en`, `en-es`, `de-en`, `fr-en`, `uk-en`, `ar-en`, `hi-en`, etc.) |
| Licencia | MPL-2.0 |
| Formato de pesos | No disponible explícitamente; se indica uso con WebAssembly (wasm) en cliente y verificación SHA-256 |

## Arquitectura y entrenamiento

Cada par de idiomas corresponde a un modelo Marian NMT de Mozilla/Firefox Translations, pensado para ejecutarse en el navegador vía WebAssembly. Existen dos variantes: `tiny` (16,3 MB) y `base-memory` (30,1 MB), que se asignan por par de idiomas según la model card. Todos los pares traducen en un solo salto hacia o desde el inglés, de modo que una traducción entre dos idiomas no ingleses requiere encadenar dos modelos a través del inglés.

La model card no detalla composición del dataset, número de tokens, técnicas de entrenamiento (RLHF/DPO no mencionados) ni innovaciones de decodificación. Los pesos proceden del registro de producción de Mozilla y se replican sin modificar, verificados con SHA-256, de modo que el comportamiento es idéntico al de los modelos oficiales de Firefox Translations.

## Capacidades

- Traducción automática neuronal entre el inglés y 52 idiomas de destino en ambos sentidos (104 pares en total).
- Ejecución offline y local en cliente mediante WebAssembly, sin llamadas a servicios externos.
- Variantes de tamaño reducido (`tiny` de 16,3 MB y `base-memory` de 30,1 MB) aptas para dispositivos con recursos limitados.
- Integración con clientes de navegador y WebView como `@ansango/translate`.
- No ofrece generación de texto abierta, razonamiento, código, matemáticas, visión, tool calling ni agentes: su única tarea declarada es `translation`.
- Capacidades multilingües limitadas a la lista de pares publicada; no hay soporte multidireccional directo entre idiomas no ingleses.
- No disponibles en la model card: modo think, función de pensamiento, capacidades multimodales, visión, audio.

## Casos de uso

- Traducción de páginas web en el navegador sin conexión: se puede usar `en-es`/`es-en` (30,1 MB) o variantes `tiny` para traducir contenido en el propio cliente mediante WebAssembly, evitando enviar texto a un servidor.
- Aplicaciones WebView en móviles o televisores: los modelos `tiny` (16,3 MB) permiten traducciones ligeras en memoria reducida sin red, ideales para interfaces de dispositivos embebidos.
- Localización en campo y entornos aislados: pares como `de-en`, `fr-en` o `ar-en` permiten کمک al personal sobre el terreno sin conexión a internet.
- Herramientas de privacidad para documentos: procesado local de texto en aplicaciones de escritorio y extensiones que no pueden subir datos a la nube.
- Procesamiento por lotes de corpus multilingües: se pueden encadenar modelos a través del inglés (por ejemplo `es-en` + `en-de`) en pipelines de traducción offline.
- Motores de traducción en aplicaciones de mensajería o chat: integración con `@ansango/translate` para traducciones de mensajes en tiempo real sin salida de datos del dispositivo.
- Traducción de contenidos de accesibilidad en web: subtítulos o texto alternativo traducidos en cliente con modelos pequeños y verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los modelos ocupan entre 16,3 MB (`tiny`) y 30,1 MB (`base-memory`) de pesos; la memoria necesaria en ejecución depende del runtime wasm y del buffer de contexto, no disponible.
- GPU recomendadas: no aplica; el diseño está orientado a ejecución en CPU/WebAssembly en cliente.
- ¿Cabe en GPU de consumo?: sí, con enorme margen; en CPU también cabe sin dificultad, pero no se han publicado cifras de latencia.
- Opciones de despliegue: cliente de navegador o WebView con runtime wasm (por ejemplo `@ansango/translate`); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no son el objetivo de estos modelos.
- Latencia y throughput: no disponibles en la model card.
- El repositorio completo ocupa 3,1 GB en disco, por lo que su uso masivo en un solo dispositivo requiere espacio suficiente o descargar pares individuales.

## Comparativa con modelos similares

No disponible: la model card no incluye comparativas con otros sistemas de traducción y no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La licencia MPL-2.0 permite uso comercial, pero obliga a conservar y distribuir la misma licencia de los archivos modificados; conviene revisar las obligaciones de la licencia en uso comercial.
- Es un espejo de terceros; la procedencia oficial es el registro de Mozilla, y la responsabilidad de actualizar los pesos recae en el autor del espejo.
- La traducción es solo hacia y desde el inglés: los pares entre dos idiomas no ingleses requieren doble salto, con posible acumulación de errores.
- No es un modelo conversacional ni generativo abierto; no admite prompts libres ni instrucciones.
- No se publican datos de sesgos, tasas de alucinación ni calidad por dominio, por lo que en producción conviene evaluar cada par por separado.
- La calidad en idiomas de pocos recursos puede ser inferior; la lista de idiomas no incluye contexto ni dominios soportados.
- El comportamiento exacto puede variar según el runtime WebAssembly y la cuantización; la model card no detalla el formato en disco ni el preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/ansango/firefox-translations
- Repositorio oficial de Mozilla Firefox Translations: https://github.com/mozilla/translations
- Registro oficial de modelos de Mozilla: https://storage.googleapis.com/moz-fx-translations-data--303e-prod-translations-data/db/models.json
- Licencia MPL-2.0: https://www.mozilla.org/en-US/MPL/2.0/
- Cliente mencionado por el autor: https://www.npmjs.com/package/@ansango/translate
