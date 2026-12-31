# Nanthasit/sakthai-context-7b-128k

## Resumen

SakThai 7B 128K es una entrada de Hugging Face que, pese a su nombre, no es un modelo con pesos: la propia model card aclara de forma explícita que "no hay pesos aquí" y que la página no se puede cargar ni ejecutar como modelo. Lo que contiene es un experimento reproducible para extender la longitud de contexto de Qwen2.5-7B-Instruct hasta aproximadamente 128.000 tokens mediante YaRN (un método de escalado de embeddings posicionales), empaquetado como receta (script `yarn-128k-adapt.py` y un `config.json`).

El autor, Nanthasit, forma parte del proyecto personal "Sak Family" y publica este repositorio como material de referencia técnica, no como artefacto listo para producción. La versión anterior de la tarjeta contenía código de carga y afirmaciones de calidad que el propio autor ha calificado de erróneas y corrigió el 25 de diciembre de 2026.

Su relevancia actual es metodológica: sirve como ejemplo documentado de adaptación de configuración posicional (YaRN) sobre una base Qwen2 con licencia Apache 2.0, aunque no existe evidencia publicada de su rendimiento ni del comportamiento del modelo extendido.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) modificado con escalado posicional YaRN |
| Parámetros totales | 7B (heredados de Qwen/Qwen2.5-7B-Instruct; los pesos no se distribuyen aquí) |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | Objetivo experimental de ~128.000 tokens (no validado ni publicado) |
| Tipos de cuantización | No disponible (el repositorio no distribuye pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos publicados; solo `yarn-128k-adapt.py` y `config.json` |

## Arquitectura y entrenamiento

La receta parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only con 7B parámetros, y propone reconfigurar sus parámetros posicionales con YaRN para escalar la ventana de atención hasta unos 128.000 tokens. El repositorio incluye únicamente el script de adaptación de configuración y el archivo de configuración resultante; no se publican pesos, no se documenta ningún proceso de ajuste fino adicional y no se especifican datos de entrenamiento (tokens, composición del dataset ni fases de RLHF/DPO más allá de las del modelo base original).

El autor advierte que el modelo modificado "nunca se publicó ni se evaluó", que los pesos completos ocuparían aproximadamente 15 GB y que el modelo 7B base de la familia sobre el que se apoyaba el experimento, `sakthai-context-7b-merged`, obtiene solo un 0,6 % en BFCL v3 para llamadas a herramientas. El script `yarn-128k-adapt.py` se actualizó el 30 de diciembre de 2026 para bloquear código remoto (`trust_remote_code=False`) y evitar guardar el token de Git, pero no se volvió a ejecutar tras ese cambio.

## Capacidades

- Ninguna capacidad verificable del modelo extendido: no existen pesos ni evaluaciones publicadas.
- Herencia teórica de Qwen2.5-7B-Instruct: generación de texto, razonamiento, código y matemáticas básicas (no validadas en esta versión adaptada).
- Soporte de tool calling: la model card lo desaconseja explícitamente para esta familia; sugiere SakThai 3B v8.1 para ese uso alternativo, y el 7B evaluado puntúa 0,6 % en BFCL v3.
- Contexto largo: hipótesis de trabajo (YaRN), no resultado medido; el autor recomienda alternativas con contexto largo nativo.
- Idiomas: inglés únicamente según los metadatos del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Referencia técnica para investigar YaRN: desarrolladores que quieran replicar la receta y medir por su cuenta la degradación o mejora de Qwen2.5-7B-Instruct al activar YaRN a 128k tokens, partiendo del script y la configuración incluidos.
- Auditoría de scripts de adaptación posicional: el archivo `yarn-128k-adapt.py` sirve como ejemplo de modificaciones de `rope_scaling` en Qwen2 y puede inspeccionarse para entender cómo se parametriza YaRN.
- Comparación de estrategias de contexto largo: útil para discutir cuándo utilizar YaRN frente a modelos con contexto nativo amplio, como Qwen3-4B-Instruct-2507 (262.144 tokens según el propio autor).
- Revisión bibliográfica y educativa: el repositorio documenta abiertamente un error corregido en la model card, lo que aporta una lección sobre reclamaciones de calidad sin evaluación.
- Base para experimentos propios de long-context en entornos académicos: permite que otros investigadores generen los pesos, entrenen o validen el comportamiento que aquí no se ha publicado.
- Reutilización comunitaria fuera del modelo: como no hay pesos, su valor práctico se limita al código de receta y configuración, útil como punto de partida y no como componente desplegable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo extendido en la información disponible. El único dato numérico aportado es el del modelo 7B de la familia (`sakthai-context-7b-merged`), que obtiene 0,6 % en BFCL v3 para llamadas a herramientas.

## Requisitos de hardware

- VRAM estimada: no aplicable; el repositorio no contiene pesos. Si alguien generase los pesos (≈15 GB en precisión original, según el autor), el requisito aproximado rondaría 16-20 GB de VRAM para trabajar con el modelo completo en half precision, aunque esto no está confirmado.
- GPU recomendadas: no disponibles para esta versión; para Qwen2.5-7B-Instruct base caben en A100, H100, RTX 4090 o equivalentes con 24 GB mínimo en cuantización.
- GPU de consumo: no hay pesos distribuidos aquí, por lo que no se puede desplegar para inferencia.
- Opciones de despliegue: no aplicables; no hay artefactos de pesos que cargar con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai 7B 128K | 7B (sin pesos publicados) | Objetivo ~128k vía YaRN, no validado | Sin datos; su base sfthai 7B obtiene 0,6 % en BFCL v3 | Apache 2.0 | Solo script y config |
| Qwen2.5-7B-Instruct | 7B | 128k nativo | Buen rendimiento general y de tool calling (referencia de la familia Qwen) | Apache 2.0 | Pesos en Hugging Face |
| Qwen3-4B-Instruct-2507 | 4B | 262.144 tokens | Contexto largo nativo recomendado por el autor para textos extensos | Apache 2.0 | Pesos en Hugging Face |
| SakThai 3B v8.1 | ~3B | No indicado en la información | Recomendado por el autor para tool calling | No disponible en la información | Pesos accesibles vía enlace de la card |

## Limitaciones y advertencias

- No existen pesos publicados: esta página no puede usarse como modelo cargable ni ejecutable, tal como advierte el propio autor.
- Calidad no verificada: el modelo extendido con YaRN nunca se evaluó ni se publicó; cualquier afirmación de rendimiento sería especulativa.
- Historial de la tarjeta: la versión original incluía código y afirmaciones de calidad erróneas, corregidas en diciembre de 2026.
- Tool calling muy deficiente en el modelo 7B de la familia (0,6 % en BFCL v3): no usar para agentes o pipelines que dependan de funciones.
- Sesgos y alucinaciones: no hay análisis publicado para esta adaptación.
- Idioma: solo inglés según los metadatos.
- Licencia: Apache 2.0 permite uso comercial de la receta; los pesos derivados del base Qwen2.5 estarían sujetos a su propia licencia Apache 2.0, aunque aquí no se distribuyen.
- Seguridad del script: fue endurecido el 30 de diciembre de 2026 (sin código remoto y sin guardar el token de Git), pero no se volvió a ejecutar tras los cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo 7B relacionado: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Alternativa recomendada para tool calling: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Alternativa recomendada para contexto largo: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Historia del proyecto: https://huggingface.co/Nanthasit/sakthai-context-7b-128k/blob/main/STORY.md
