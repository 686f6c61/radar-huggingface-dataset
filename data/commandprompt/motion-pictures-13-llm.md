# CommandPrompt/motion-pictures-13.llm

## Resumen

`CommandPrompt/motion-pictures-13.llm` es un repositorio alojado en Hugging Face que, pese a su extensión `.llm` y a la etiqueta `llm-store`, no contiene un modelo de lenguaje. Según la model card, se trata de una escena 3D de Houston reconstruida como 1.010.454 puntos distribuidos en 36 cuadros temporales, con un modelo de escena denominado Luxar y un visor WebGL2 propio. El artefacto principal es un vídeo de 30 segundos (1080x1920, 30 fps, con audio) acompañado de un `manifest.json` con formato `ae.motion_picture/0.1` y un registro `ledger.jsonl` con operaciones PROPOSE y SEAL.

El autor, CommandPrompt, lo publica dentro de un ecosistema denominado æ-space, con visor accesible vía Plæyr. El repositorio ocupa 0,0 GB y no contiene pesos de red neuronal, tokenizador ni configuración de inferencia. No hay pipeline declarado, ni licencia, ni idiomas especificados, ni descargas ni likes en el momento de la consulta.

Por tanto, esta ficha describe un artefacto de datos multimedia y no un modelo de IA generativa. Cualquier evaluación como LLM carece de sentido técnico: no hay parámetros, no hay contexto, no hay cuantización. Se documenta lo disponible y se marcan como "no disponible" los campos propios de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; artefacto de escena 3D/vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vídeo no incluye voces ni subtítulos) |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefactos: `film13.mp4`, `manifest.json`, `ledger.jsonl`) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal ni proceso de entrenamiento. La model card menciona un "modelo de escena Luxar" y un visor WebGL2, pero no aporta detalles sobre parámetros, capas, datos de entrenamiento, tokens, RLHF, DPO ni innovaciones de inferencia. El contenido es una reconstrucción de una escena real de Houston como nube de 1.010.454 puntos repartida en 36 cuadros, donde el tiempo se trata como una dimensión adicional.

El artefacto se distribuye con un manifiesto `ae.motion_picture/0.1` y un libro de recibos `ledger.jsonl` que registra operaciones PROPOSE y SEAL de `HUMAN://ROOT` con su frase textual, además de un RECEIPT tras volver a descargar del Hub. La model card aclara que esta carpeta no es un paquete `.llm` firmado (eso corresponde a la película 17). Las únicas mediciones declaradas son el sha256 y la duración vía ffprobe; la reproducción en iPhone y en navegador no está verificada.

## Capacidades

- Reproducción de un vídeo de 30,0 s en 1080x1920 a 30 fps con audio.
- Visualización de una escena 3D de Houston como nube de puntos temporal de 1.010.454 puntos en 36 cuadros.
- Visor WebGL2 propio accesible a través de Plæyr dentro del æ-space.
- Manifiesto estructurado `ae.motion_picture/0.1` para describir el artefacto.
- Registro de integridad mediante `ledger.jsonl` con operaciones PROPOSE, SEAL y RECEIPT.
- Verificación de integridad por sha256 del fichero `film13.mp4`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modo thinking.

## Casos de uso

- Archivo y preservación de reconstrucciones 3D: el artefacto conserva una escena de Houston como nube de puntos temporal con hash verificable, útil para estudios de patrimonio digital y comparación entre capturas.
- Visualización científica de datos espacio-temporales: los 36 cuadros con el tiempo como dimensión permiten inspeccionar la evolución de una escena real en un visor WebGL2.
- Demostración de formatos `ae.motion_picture`: sirve como ejemplo de referencia para implementar el manifiesto y el libro de recibos en otras publicaciones.
- Verificación de integridad en pipelines de datos: el sha256 y el `ledger.jsonl` permiten auditar la descarga y el sellado del artefacto en flujos automatizados.
- Investigación sobre procedencia y sellado de artefactos: el registro PROPOSE/SEAL de `HUMAN://ROOT` documenta un modelo de atestación reproducible.
- Material de prueba para visores WebGL2: el vídeo y la nube de puntos sirven para validar renderizado, reproducción y decodificación en navegador.
- Docencia sobre formatos multimedia y metadatos: el manifiesto y el recibo ofrecen un caso concreto de empaquetado de contenido audiovisual con trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de lenguaje).
- GPU recomendadas: no aplica; el visor es WebGL2 y se ejecuta en navegador.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: visor Plæyr en el æ-space (`commandprompt-plaeyr.static.hf.space`); reproducción del `film13.mp4` con cualquier reproductor compatible con H.264 y audio.
- Latencia y throughput: no disponibles; la model card indica que la reproducción en iPhone y en navegador no está medida.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables del mismo ecosistema æ-space ni modelos de lenguaje con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: la extensión `.llm` y la etiqueta `llm-store` pueden inducir a error; no contiene pesos, tokenizador ni configuración de inferencia.
- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco explícito.
- No se especifican idiomas; el vídeo no incluye voces ni subtítulos.
- La reproducción en iPhone y en navegador no está verificada por el autor.
- La carpeta no es un paquete `.llm` firmado; solo la película 17 lo es, según la model card.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes, sin señal de adopción.
- Riesgo de alucinación y sesgos: no aplica al no ser un modelo generativo de texto.
- La integridad depende del sha256 declarado y del `ledger.jsonl`; conviene reverificar la descarga antes de usar el artefacto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-13.llm
- Visor Plæyr: https://commandprompt-plaeyr.static.hf.space/?v=https://huggingface.co/CommandPrompt/motion-pictures-13.llm/resolve/main/film13.mp4&ae
- Vídeo directo: https://huggingface.co/CommandPrompt/motion-pictures-13.llm/resolve/main/film13.mp4
