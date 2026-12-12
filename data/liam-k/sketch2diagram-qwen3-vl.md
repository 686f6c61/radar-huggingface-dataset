# liam-k/sketch2diagram-qwen3-vl

## Resumen

sketch2diagram-qwen3-vl es un adaptador LoRA publicado por el usuario liam-k sobre el modelo base Qwen/Qwen3-VL-4B-Instruct. Su funcion es convertir fotografias o capturas de diagramas dibujados a mano, en pizarra, en papel electronico o ya limpios en codigo de diagrama estructurado en tres dialectos: Mermaid, D2 y Excalidraw-Compact, un JSON de escena canonico que se expande uno a uno a Excalidraw v2. El repositorio contiene unicamente los pesos del adaptador (259,3 MiB) mas las configuraciones, no los pesos del modelo base.

El modelo resuelve un problema concreto de ingenieria: transformar bocetos visuales en representaciones textuales compilables y verificables, en lugar de generar descripciones libres. Para ello se apoya en una arquitectura multimodal vision-lenguaje de 4B parametros con ventana de contexto amplia, sobre la que se anade un adaptador LoRA de rango 32 que cubre tanto el modelo de lenguaje como las proyecciones del torre de vision (merger y deepstack), permitiendo que las caracteristicas visuales tempranas, medias y finales se adapten al dominio de los diagramas.

Su relevancia actual radica en el enfoque de evaluacion: las metricas se calculan con verificacion de compilador activada y se centran en topologia (Entity-F1, Conn-F1, Subgraph-F1, Normalized Graph Edit Distance, isomorfismo exacto), no solo en la tasa de compilacion. Es un ejemplo de entrenamiento con RLVR (GRPO) orientado a una tarea de estructura, distribuido bajo licencia Apache-2.0 y ejecutable en Apple Silicon con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (Qwen3-VL) con adaptador LoRA; tokens de razonamiento desactivados en entrenamiento e inferencia |
| Parametros totales | 4B (modelo base Qwen/Qwen3-VL-4B-Instruct); adaptador de 271.908.471 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, de |
| Licencia | Apache-2.0 |
| Formato de pesos | adaptador LoRA para MLX (mlx-vlm); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un transformer multimodal de tipo vision-lenguaje. Sobre el se aplica un LoRA con rango 32, escala 2.0 y dropout 0.05, que afecta a 260 capas lineales. De forma destacable, el adaptador no se limita al modelo de lenguaje: tambien cubre las proyecciones merger y deepstack del torre de vision, de modo que se adaptan las caracteristicas visuales en distintas profundidades. El entrenamiento alcanza un pico de memoria de aproximadamente 11,25 GB en Apple Silicon de 32 GB. Los tokens de razonamiento (etiquetas think) estan desactivados tanto en entrenamiento como en inferencia.

Los datos de entrenamiento se generan a partir de una representacion intermedia de grafo tipada (graph IR) y se filtran mediante ida y vuelta por compilador real y comprobacion de isomorfismo dirigido exacto, en cuatro regimenes visuales: limpio, rough.js, papel electronico y fotografia de pizarra. El pipeline incluye una etapa de SFT y un refuerzo con GRPO bajo el paradigma topology-RLVR, es decir, recompensa basada en la correccion topologica del grafo generado. El benchmark y las muestras del corpus estan publicados en el dataset liam-k/sketchgraph-bench. La configuracion de entrenamiento esta en stage3_4b_sft_cfg.json.

## Capacidades

- Conversion de imagenes de diagramas (boceto a mano, pizarra, papel electronico, captura limpia) a codigo Mermaid valido.
- Conversion al lenguaje D2.
- Conversion a Excalidraw-Compact, JSON de escena canonico expandible a Excalidraw v2 mediante la funcion expand_excalidraw.
- Entrada image-text-to-text: procesa imagen y prompt de texto.
- Generacion de estructuras de grafo con entidades y conexiones, evaluable mediante compilador.
- Multilingue limitado a ingles y aleman.
- Sin modo de razonamiento explicito: los tokens think estan desactivados por diseno.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de pizarras en equipos de ingenieria: fotografiar un diagrama de arquitectura dibujado en una pizarra y obtener Mermaid para incluirlo en documentacion versionada en Git, aprovechando el entrenamiento especifico sobre el regimen visual de pizarra.
- Conversion de apuntes en papel electronico a diagramas editables: un usuario de e-ink puede exportar el boceto y obtener D2 o Excalidraw para retocar la topologia en una herramienta vectorial.
- Generacion de diagramas para documentacion tecnica: a partir de una captura limpia de un diagrama existente, producir el codigo fuente Mermaid que lo reproduce, con verificacion de compilacion para garantizar que el resultado es valido.
- Migracion entre herramientas de diagramacion: convertir un diagrama en formato Excalidraw a Mermaid o D2 para integrarlo en pipelines de documentacion como Markdown o MkDocs.
- Creacion de material didactico: transformar esquemas dibujados en clase en diagramas estructurados y reutilizables, reduciendo el trabajo manual de redibujado.
- Prototipado rapido en local sobre Apple Silicon: al ejecutarse con MLX y requerir unos 11,25 GB de pico en entrenamiento, es viable en un Mac de 32 GB para pruebas de conversion sin depender de servicios en la nube.
- Evaluacion de pipelines de extraccion de grafos: usar el modelo como referencia en tareas de grafo-a-codigo con metricas de topologia, dado que el autor publica el benchmark asociado.

## Benchmarks y rendimiento

Evaluacion con verificacion de compilador activada, temperatura 0.0. Metricas: CSR (tasa de compilacion correcta), Entity-F1, Conn-F1, Subgraph-F1, NormGED (distancia de edicion de grafo normalizada, menor es mejor), Exact Iso (isomorfismo exacto) y latencia p50.

| Dataset | n | CSR↑ | Entity-F1↑ | Conn-F1↑ | Subgraph-F1↑ | NormGED↓ | Exact Iso↑ | p50 Lat↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| omnidiagram_mmd_test/test_100.jsonl | 100 | 0,970 | 0,948 | 0,805 | 0,950 | 0,206 | 0,440 | 38,79 s |
| pilot_md/test_60.jsonl | 60 | 0,950 | 0,574 | 0,408 | 0,614 | 0,529 | 0,167 | 15,00 s |
| stage2_v1/test_90.jsonl | 90 | 0,922 | 0,505 | 0,363 | 0,568 | 0,581 | 0,122 | 26,81 s |
| stage3_v1/test_90.jsonl | 90 | 0,944 | 0,577 | 0,385 | 0,582 | 0,573 | 0,167 | 26,18 s |

No se han publicado comparaciones con modelos alternativos en la informacion disponible; el autor remite a docs/stage2_results.md del informe del proyecto para tablas completas y ablaciones.

## Requisitos de hardware

- Memoria: el autor reporta un pico de aproximadamente 11,25 GB durante el entrenamiento del adaptador en Apple Silicon de 32 GB. Para inferencia no se especifica consumo exacto.
- GPU: no se documentan GPU NVIDIA recomendadas; la libreria indicada es MLX, orientada a Apple Silicon (chips M-series).
- Cabe en hardware de consumo: si, en un Mac con al menos 32 GB de memoria unificada segun los datos de entrenamiento; no se confirma el minimo para inferencia.
- Despliegue: MLX mediante mlx-vlm (pip install 'mlx-vlm[train]') y el modulo mlx_vlm.generate con --adapter-path. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: p50 entre 15,00 s y 38,79 s por muestra segun el dataset, con max-tokens 1536 y verificacion de compilador activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sketch2diagram-qwen3-vl (este) | 4B + LoRA rango 32 | no disponible | Boceto a Mermaid/D2/Excalidraw con RLVR topologico | Apache-2.0 | Adaptador en Hugging Face; requiere modelo base |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | Vision-lenguaje generalista | no disponible en la informacion | Pesos completos en Hugging Face |
| Alternativas especializadas en diagrama-a-codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos densos de 20 a 40 nodos con escritura manual intensa siguen siendo el principal modo de fallo; el cuello de botella es el OCR de entidades, no la sintaxis.
- El refuerzo con GRPO puede intercambiar algo de tasa de compilacion por precision topologica en subgrafos Mermaid densos.
- Los renders sinteticos aproximan, pero no sustituyen, fotografias reales de pizarra o cuaderno.
- El autor recomienda evaluar siempre con verificacion de compilador activada y reportar metricas de topologia junto a la CSR.
- Solo se declaran ingles y aleman como idiomas; no hay soporte documentado de castellano.
- Los tokens de razonamiento estan desactivados, por lo que no hay cadena de pensamiento explicita.
- Es un adaptador: sin cargar el modelo base Qwen/Qwen3-VL-4B-Instruct no es funcional. El repositorio no incluye los pesos base.
- Licencia Apache-2.0, sin restricciones adicionales documentadas para uso comercial, aunque conviene verificar la licencia del modelo base por separado.
- Riesgo de alucinacion en la transcripcion de texto manuscrito y en la inferencia de conexiones no dibujadas explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liam-k/sketch2diagram-qwen3-vl
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de benchmark: https://huggingface.co/datasets/liam-k/sketchgraph-bench
- Informe del proyecto (referenciado): docs/stage2_results.md
- Configuracion de entrenamiento (referenciada): stage3_4b_sft_cfg.json
