# Failing9617/pocket-tts-czech-onnx

## Resumen

Pocket TTS Czech ONNX es una exportación a formato ONNX del modelo de síntesis de voz Pocket TTS de Kyutai, adaptado al checo por Václav Volhejn y convertido a ONNX por el usuario Failing9617 mediante la herramienta de thewh1teagle. El modelo resuelve la generación de voz en checo con capacidad de clonación zero-shot, y su interés principal reside en que está empaquetado específicamente para ejecutarse en el navegador a través de onnxruntime-web, lo que permite síntesis de voz completamente local sin servidor.

El repositorio se divide en dos grafos: un modelo principal de 174 MB (transformer del flow LM cuantizado a int8) y un encoder de voz de 39 MB para clonación zero-shot. Los pesos provienen del modelo original de Kyutai y de la adaptación checa de Volhejn, con licencia CC-BY-4.0. El modelo está entrenado sobre habla del parlamento checo (ParCzech4Speech, ÚFAL, Universidad Carolina), lo que condiciona su registro formal y predominantemente masculino.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a desarrolladores que quieran integrar TTS checo en aplicaciones web sin depender de infraestructura externa. Su tamaño reducido (0,2 GB de repositorio) lo hace apto para descarga en cliente, aunque con limitaciones claras de contexto de audio y de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai): flow LM transformer con encoder de voz para clonación zero-shot; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de voz recomendada por debajo de ~20 s; el modelo se detiene tras la primera frase) |
| Tipos de cuantizacion | int8 en el transformer del flow LM (model.onnx); encoder sin cuantización especificada |
| Idiomas soportados | checo (cs) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (model.onnx de 174 MB, encoder.onnx de 39 MB, assets.json, manifest.json) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de síntesis de voz con un flow LM basado en transformer y un encoder de voz separado que habilita clonación zero-shot a partir de una muestra de referencia. La exportación a ONNX separa ambos componentes en dos grafos independientes optimizados para onnxruntime-web: el grafo principal (`model.onnx`, 174 MB) contiene el transformer del flow LM cuantizado a int8, y el encoder (`encoder.onnx`, 39 MB) procesa la referencia de voz para la clonación. Los metadatos de configuración, tokenizador y la voz integrada `cs_m_zenisek` se distribuyen en `assets.json`, mientras que `manifest.json` recoge tamaños y hashes de los ficheros.

Los datos de entrenamiento proceden de ParCzech4Speech (ÚFAL, Universidad Carolina, CC-BY 4.0), un corpus de habla del parlamento checo. Esto implica un dominio acústico formal y mayoritariamente masculino, lo que puede limitar la naturalidad en registros coloquiales o en voces femeninas. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no detalla estos extremos.

## Capacidades

- Síntesis de voz en checo a partir de texto, con salida de audio generada localmente.
- Clonación de voz zero-shot mediante el encoder de voz, usando una referencia de audio de hasta aproximadamente 20 segundos.
- Voz integrada `cs_m_zenisek` disponible sin necesidad de referencia externa.
- Ejecución en navegador mediante onnxruntime-web, sin dependencia de servidor.
- Empaquetado con tokenizador y configuración incluidos en `assets.json`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades beyond TTS.
- No se documenta soporte multilingüe más allá del checo.

## Casos de uso

- Síntesis de voz en aplicaciones web estáticas: el modelo puede cargarse en el cliente vía onnxruntime-web y generar audio sin backend, adecuado para demos, prototipos y herramientas educativas que necesiten TTS checo sin infraestructura.
- Accesibilidad en sitios web checos: lectura en voz alta de contenido para usuarios con discapacidad visual, ejecutada localmente en el navegador y sin enviar texto a servidores externos.
- Clonación de voz para locuciones personalizadas: con una referencia de hasta 20 segundos, se puede generar una voz concreta para narrar contenido, útil en podcasts o vídeos generados por pipeline.
- Pruebas comparativas de síntesis: el repositorio se usa en la aplicación TTS lab (chylek/tts-lab) para comparar síntesis concatenativa frente a Pocket TTS, lo que lo hace idóneo para experimentación académica en entornos web.
- Integración en asistentes de voz de escritorio o web para checo: al ser ONNX, puede ejecutarse en runtimes locales (onnxruntime nativo) además del navegador, sirviendo como capa TTS en asistentes de dominio formal.
- Generación de audiolibros o avisos institucionales en checo: el registro formal del corpus de entrenamiento (parlamento) encaja con la locución de textos administrativos o informativos, alimentando el modelo frase a frase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (174 MB + 39 MB), la huella en memoria es reducida y cabe en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en navegador (CPU/GPU del cliente vía WebGPU o WASM), por lo que no requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,2 GB).
- Opciones de despliegue: onnxruntime-web (navegador), onnxruntime nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pocket TTS Czech ONNX (este) | no disponible | referencia ~20 s; corta tras primera frase | cs | CC-BY-4.0 | ONNX (int8) |
| vvolhejn/pocket-tts-czech (modelo base) | no disponible | no disponible | cs | no disponible en la informacion | pesos originales (no ONNX) |
| Pocket TTS original (Kyutai) | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, idioma y licencia.

## Limitaciones y advertencias

- El modelo se detiene tras la primera frase: es necesario alimentarlo sentencia a sentencia, lo que complica la síntesis de párrafos largos y exige segmentación previa.
- Dominio de entrenamiento restringido: habla del parlamento checo, formal y mayoritariamente masculina; puede sonar poco natural en registros coloquiales o con voces femeninas.
- Solo checo: no hay soporte documentado de otros idiomas.
- La clonación zero-shot requiere mantener la referencia de audio por debajo de aproximadamente 20 segundos; referencias más largas pueden degradar el resultado.
- Riesgo de alucinación acústica y artefactos en textos fuera de dominio, aunque no se documenta explícitamente.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar a Kyutai, a Václav Volhejn, al exportador thewh1teagle y al corpus ParCzech4Speech (ÚFAL, Universidad Carolina).
- Modelo con cero descargas y cero likes: no hay evidencia de validación comunitaria ni de mantenimiento activo.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento; su uso está acotado a TTS.

## Enlaces

- Hugging Face: https://huggingface.co/Failing9617/pocket-tts-czech-onnx
- Modelo base checo: https://huggingface.co/vvolhejn/pocket-tts-czech
- Repositorio Pocket TTS de Kyutai: https://github.com/kyutai-labs/pocket-tts
- Exportador ONNX: https://github.com/thewh1teagle/pocket-tts-onnx
- Aplicación TTS lab: https://github.com/chylek/tts-lab
