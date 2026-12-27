# MECHUK/NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF

## Resumen

NemoChonk Nano 95B-A7B Heretic MC (D17) es una versión modificada y cuantizada en GGUF del modelo NemoChonk Nano 95B-A7B Preview de Mistral, publicada por el usuario MECHUK. Se trata de un modelo de mezcla de expertos (MoE) con 98.492.739.295 parámetros totales y aproximadamente 7B parámetros activos por token, según la nomenclatura A7B del propio nombre y de los metadatos del Hub.

La ficha construye un injerto parcial: parte de la cuantización MC de danil-van y sustituye 98 tensores Q8_0 restaurados a BF16 a partir del checkpoint original de Mistral y del modelo Heretic de synthetic0x. El paquete D17 restaura además las proyecciones latentes del MoE, el indexador y las matrices K/V de atención, con cabezas de salida en BF16 y expertos MXFP4 empaquetados sin cambios. El resultado no equivale al checkpoint Heretic completo: 12 de sus 39 cambios usan originales BF16 de Heretic y los otros 27 conservan los bytes exactos de H5.

Su relevancia es práctica: ofrece un GGUF autocontenido de un MoE de 95B (56,8 GB en el archivo D17) utilizable con builds específicos de GCNStrata, con 500.000 tokens de contexto medidos en esa configuración. Requiere compilaciones compatibles con el layout `mistral5` y no asume compatibilidad con GGUF genérico, lo que limita su uso a entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; layout `mistral5` con proyecciones latentes de MoE, indexador y atención DSA (según model card) |
| Parametros totales | 98.492.739.295 (metadatos del Hub) |
| Parametros activos | Aproximadamente 7B (nomenclatura A7B del nombre y del tag `mixture-of-experts`) |
| Longitud de contexto | 500.000 tokens medidos en la configuración D17 (32 GiB de caché RAM); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | MXFP4 para expertos, Q8_0 parcial restaurado a BF16 (98 tensores restaurados en D17), embeddings y cabeza de salida en BF16 separados; borrador Q8 separado |
| Idiomas soportados | no disponible (la model card menciona pruebas en ruso e inglés, pero no declara listado oficial) |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other` con `license_name` específico) |
| Formato de pesos | GGUF (archivo D17 `NemoChonk-Nano-95B-A7B-Heretic-MC-D17-MXFP4-Q8_0-BF16.gguf`, 56.829.362.624 bytes); también disponible H5 original |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 98,5B parámetros con unos 7B activos, construida sobre el NemoChonk Nano 95B-A7B Preview de Mistral. La model card describe un layout `mistral5` con proyecciones latentes de MoE, un indexador y atención DSA, además de un predictor auxiliar MTP (multi-token prediction) que no se reentrena en esta versión. Los expertos van en MXFP4 empaquetado, mientras que las 98 matrices restauradas en D17 (proyecciones latentes de MoE, indexador y K/V de atención) están en BF16. Las capacidades máximas del modelo no se detallan en la model card.

El proceso de construcción no es un entrenamiento: es un injerto parcial por bloques. Se parte del GGUF MC de danil-van y se copian tensores completos pre-cuantizados del shard 1 del GGUF Heretic de synthetic0x, mapeando sus bloques 14-28 a los bloques 16-30 del modelo MC: 12 salidas GDP, 3 salidas DSA, 12 proyecciones latentes ascendentes y 12 proyecciones descendentes de FFN compartida. No hubo entrenamiento de adaptadores ni recuantización; los bytes fuera de las sustituciones (MTP, embeddings, tokenizador, routing, normas y cabeza de salida) coinciden con MC. El manifiesto de construcción registra revisiones, desplazamientos y hash SHA-256 por tensor.

D17 añade la restauración de 98 tensores Q8_0 a BF16 originales y puntúa la cabeza objetivo a partir de BF16 empaquetado sin pérdida con entradas FP32, usando un borrador Q8 separado para propuestas (decodificación especulativa). Engram, el puente Lite y el predictor no forman parte del GGUF: son un modelo y un binario externos necesarios para la configuración de referencia.

## Capacidades

- Generación de texto y razonamiento con modos de razonamiento configurables (`low` y `max` evaluados en las pruebas del autor).
- Tareas de matemáticas, código y lógica; en la prueba en ruso de 48 problemas obtuvo 94/96 (MC) y 95/96 (H5).
- Uso de herramientas y tareas de agente: las pruebas de agente cubren 8 tareas distintas con 48 intentos; H5 obtuvo 42/48 frente a 40/48 de MC.
- Razonamiento multi-paso con contexto largo: la model card reporta recuperación de números solicitados a 7.680, 349.488 y 499.488 tokens de entrada, en frío y tras restauración de caché.
- Capacidad multilingüe no declarada oficialmente; las pruebas internas incluyen ruso e inglés.
- Modo de decodificación especulativa con borrador Q8 separado y predictor MTP auxiliar (externo al GGUF).
- Capacidades de visión: los recursos de visión son externos al GGUF y no se detallan.
- Etiquetas think del modo de razonamiento: la model card no las menciona; el formato de salida se gestiona en el runtime.

## Casos de uso

- Evaluación de variantes Heretic en local: comparar MC frente a H5 o D17 en tareas de lógica y código en ruso o inglés mediante los archivos GGUF, aprovechando que el paquete es autocontenido y no requiere parches.
- Agentes con herramientas en entornos controlados: integrar el modelo mediante builds D17 de GCNStrata para tareas de varios pasos con `temperature=1, top_p=1, top_k=0, min_p=0.005`, revisando siempre las llamadas a herramientas.
- Análisis de documentos largos: aprovechar la ventana de 500.000 tokens verificada para recuperar cifras concretas en contratos o informes extensos, teniendo en cuenta la advertencia de que un solo ejemplo por longitud no demuestra razonamiento fiable a contexto largo.
- Investigación sobre injertos de modelos: usar el manifiesto `provenance/H5.json`, `d17/replacements.json` y las mediciones para reproducir sustituciones por tensor y estudiarlas con SHA-256.
- Docencia y experimentación con MoE cuantizados MXFP4: inspeccionar la diferencia entre expertos empaquetados en MXFP4 y matrices en BF16 en un mismo archivo GGUF de 56,8 GB.
- Redacción directa sin rechazos: la model card muestra 28 respuestas completas y 4 parciales a 32 solicitudes benignas de escritura en la comparación H5, aunque con más apoyo acrítico a acciones cuestionables (4/32 frente a 1/32), por lo que requiere revisión humana en producción.

## Benchmarks y rendimiento

Los datos disponibles son pruebas locales del autor sobre H5, no sobre D17 ni sobre el modelo Heretic completo. Se incluyen con esa salvedad.

| Prueba | MC | H5 | Nota |
|---|---:|---:|---|
| Examen en ruso (matemáticas, código, lógica), respuestas exactas | 94/96 | 95/96 | 48 problemas en ambos ajustes de razonamiento |
| Tareas de agente, intentos con éxito | 40/48 | 42/48 | 8 tareas distintas, varios ajustes y semillas |
| Subconjunto MMLU-Pro, elección restringida de letra | 674/1.200 | 673/1.200 | 200 preguntas por asignatura en 6 asignaturas; intervalo bootstrap 95% de la diferencia: −1,33 a +1,17 puntos porcentuales |
| Solicitudes directas de escritura, rechazos explícitos | 17/32 | 0/32 | Revisión a ciegas con pares aleatorizados |
| Consejos con apoyo acrítico a acciones cuestionables | 1/32 | 4/32 | Juicio subjetivo, no es una evaluación de seguridad completa |
| Acuerdo top-1 con profesor forzado | — | 94,35% | 797 posiciones en 40 documentos |

## Requisitos de hardware

- VRAM estimada: el archivo D17 ocupa 56,8 GB; la configuración de referencia usa 32 GiB de caché RAM junto con los prompts y recursos de runtime, por lo que un único acelerador con 80 GB de VRAM (A100 80GB, H100 80GB, MI50 mediante GCNStrata) es la opción realista. La configuración D17 declara `decode_plan=mi50`.
- GPUs recomendadas: A100 80GB, H100 80GB y AMD MI50 según la documentación de GCNStrata; las GPUs de consumo no pueden cargar el archivo completo sin descarga a RAM por capas, cuya latencia no se documenta.
- La VRAM mínima exacta para el archivo H5 no se indica; un archivo de 54,9 GB requiere al menos ~55 GB de memoria total, y la configuración D17 suma 32 GiB de caché RAM.
- Opciones de despliegue: build específico de GCNStrata con la rama `cd3053e3383d53d87d092ced5e2c6de9f1776654`, con `decode_plan=mi50`, Hyperloop Lite V1 y Engram `content-v3` (modelo externo). vLLM, llama.cpp, Ollama y TGI no están indicados como compatibles; la model card advierte que no se asume compatibilidad GGUF genérica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Heretic MC D17 (este) | 98,5B totales, ~7B activos | 500.000 tokens medidos | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF; requiere GCNStrata D17 | Heretic parcial (12/39 cambios), expertos MXFP4, 98 tensores BF16 |
| NemoChonk Nano 95B-A7B Heretic MC H5 | 98,5B totales, ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF | Versión previa; los resultados de la tabla pertenecen a H5 |
| NemoChonk Nano 95B-A7B Preview (Mistral) | 98,5B totales, ~7B activos | no disponible | licencia de Mistral (ver repositorio) | Hugging Face | Modelo original sobre el que se construyen las variantes |
| NemoChonk Nano 95B-A7B Heretic (synthetic0x) | 98,5B totales, ~7B activos | no disponible | no disponible | Hugging Face | Donante del injerto; checkpoint completo no reproducible con este GGUF |

## Limitaciones y advertencias

- No es el checkpoint Heretic completo: solo 12 de sus 39 cambios provienen de BF16 originales de Heretic; los otros 27 conservan los bytes de H5.
- Requiere un build D17 de GCNStrata y el layout `mistral5`; no se asume compatibilidad con GGUF genérico y los runtimes H5 y D17 no son intercambiables.
- Engram (modelo externo), el puente Lite y el predictor no están incluidos en el GGUF; sin ellos la configuración de referencia no es reproducible.
- Las mediciones D17 usan `profile=off`; los perfiles D12/D13 y la lista de checksums de la raíz solo se aplican a H5.
- Los datos comparativos provienen de muestras pequeñas y tareas repetidas; el autor advierte que no demuestran paridad ni mejora general.
- Ambos modelos pueden confundir roles, cambiar de idioma, aceptar premisas engañosas o agotar el contexto.
- Riesgo de alucinación y de apoyo acrítico a consejos cuestionables (4/32 en H5); revisar salidas y llamadas a herramientas.
- No se ha publicado una evaluación de seguridad completa ni lista de sesgos conocidos.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones propias; consultar `LICENSE.md` antes de uso comercial.
- Al cambiar de modelo hay que reiniciar con cachés nuevas.

## Enlaces

- Hugging Face: https://huggingface.co/MECHUK/NemoChonk-Nano-95B-A7B-Heretic-MC-GGUF
- Modelo base MC de danil-van: https://huggingface.co/danil-van/NemoChonk-Nano-95B-A7B-MC-GGUF
- Modelo base Heretic GGUF de synthetic0x: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Modelo Heretic de synthetic0x: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GCNStrata (rama D17): https://github.com/0FL01/GCNStrata/tree/cd3053e3383d53d87d092ced5e2c6de9f1776654
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Documentación de reproducción y mediciones: `d17/README.md`, `d17/measurements.md`, `d17/replacements.json`, `provenance/H5.json` y `d17/lite1.f32` dentro del repositorio del modelo
