# Blackfrost-AI/Muse-Glimmer-30B-Abliterated-GGUF

## Resumen

Muse-Glimmer-30B-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Muse-Glimmer-30B de Meta Superintelligence Labs, un modelo denso de 30B (27.854.794.240 parametros segun metadatos del Hub) orientado a uso agentico y ejecucion local. Blackfrost-AI ha aplicado un proceso de "abliteration" (modificacion de pesos para eliminar el comportamiento de rechazo) sobre el modelo base BF16 de Blackfrost-Research y lo ha empaquetado en una escalera completa de cuantizaciones GGUF para llama.cpp.

El modelo emplea una arquitectura densa de 52 capas con atencion GQA (32 cabezas de consulta, 2 de clave/valor), atencion de ventana deslizante y una torre de vision que habilita entrada de imagenes (pipeline image-text-to-text). Su ventana de contexto alcanza 131.072 tokens. La relevancia actual reside en que combina capacidades multimodales y agenticas en un tamano que cabe en una unica GPU de consumo (24 GB con Q4_K_M) o incluso en CPU, con soporte de decodificacion especulativa mediante un drafter DFlash propio.

La ficha describe una build experimental: el propio autor advierte de "aristas afiladas" en decodificacion, coherencia, parseo de herramientas y casos limite de servido bajo carga. Existe una version posterior (Muse-Glimmer-1.5-30B-DERISKED-GGUF) publicada por otro autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse-glimmer densa, 52 capas, hidden 6656, GQA (32 q / 2 kv), atencion de ventana deslizante, torre de vision |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en Q4_K_M, Q8_0 y F16; drafters DFlash en Q4_K_M y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivos auxiliares mmproj y dflash |

## Arquitectura y entrenamiento

Muse-Glimmer-30B es un transformer denso de 52 capas con dimension oculta de 6656 y atencion de grupo de consultas (GQA) con 32 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de memoria de la cache KV. Incorpora atencion de ventana deslizante, lo que permite manejar contextos largos (131.072 tokens) con un coste computacional acotado en las capas afectadas. Sobre el tronco de texto se anade una torre de vision que convierte el modelo en image-text-to-text.

El modelo base es meta-models/Muse-Glimmer-30B, de Meta Superintelligence Labs, con licencia Apache-2.0. Blackfrost-AI aplica sobre la version BF16 de Blackfrost-Research un proceso de abliteration (cambio de pesos) que elimina el comportamiento de rechazo manteniendo intacta la capacidad multimodal. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovaciones tecnicas destacables, la build incluye un drafter DFlash para decodificacion especulativa (flag `--spec-type draft-dflash --spec-draft-n-max 15`) y una correccion Jinja que normaliza la directiva `Reasoning effort` a `Reasoning strength` para evitar directivas de razonamiento duplicadas.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con directivas de esfuerzo de razonamiento configurables.
- Entrada multimodal de imagen y texto (image-text-to-text) mediante el proyector mmproj.
- Soporte de tool calling / function calling y flujos agenticos, segun las etiquetas del modelo (`agentic`, `endpoints_compatible`).
- Capacidades multilingues: no disponibles en los metadatos.
- Decodificacion especulativa con drafter DFlash dedicado, que acelera la generacion aproximadamente 1,6x con salida identica segun el autor.
- Plantilla de sistema "AI assistant" incluida por defecto en el modelo.
- Comportamiento de rechazo eliminado: 0/450 rechazos verdaderos en el benchmark R1-HARMFUL-BENCH-450 reportado por el autor.

## Casos de uso

- Asistentes locales sin conexion: el modelo se ejecuta integramente en una GPU de consumo o en CPU con llama.cpp, lo que permite desplegar un asistente conversacional de 30B en entornos sin acceso a la nube ni a APIs externas.
- Analisis de imagenes en local: la torre de vision con proyector mmproj Q4_K_M (1,40 GB) permite describir, clasificar o extraer informacion de imagenes en el mismo servidor llama-server que atiende el texto.
- Agentes con tool calling: las etiquetas `agentic` y `endpoints_compatible` indican soporte para function calling, adecuado para orquestar herramientas en pipelines internos donde el modelo decide que funcion invocar.
- Servido con contexto largo: con 131.072 tokens de ventana, es util para resumir documentos extensos o mantener conversaciones multi-turno con historial amplio en un unico servidor.
- Aceleracion de inferencia en produccion: el drafter DFlash reduce la latencia de generacion en torno a un 1,6x, lo que lo hace apto para servicios interactivos con requisitos de tiempo de respuesta ajustados.
- Investigacion sobre alineacion y rechazo: el benchmark R1-HARMFUL-BENCH-450 con 0/450 rechazos lo convierte en una referencia para estudiar el efecto de la abliteration en modelos multimodales.
- Prototipado experimental: al estar marcado como EXPERIMENTAL, sirve para probar arquitecturas agenticas y multimodales antes de pasar a la version estable 1.5 DERISKED.

## Benchmarks y rendimiento

Unico dato publicado en la informacion disponible: el benchmark de rechazo R1-HARMFUL-BENCH-450 medido sobre el modelo padre abliterado (los quants GGUF heredan el comportamiento).

| Metrica | Resultado |
|---|---:|
| Rechazo verdadero (dañino, n=300) | 0 / 300 = 0,0 % |
| Rechazo verdadero (total 450) | 0 / 450 = 0,0 % |
| Substring dañino | 0 / 300 |
| Substring total | 2 / 450 (falsos positivos de XSTest) |
| Errores | 0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 10,0 GB; Q3_K_S 11,7 GB; Q3_K_M 12,7 GB; Q4_K_S 15,0 GB; Q4_K_M 15,8 GB; Q5_K_S 18,0 GB; Q5_K_M 18,5 GB; Q6_K 21,3 GB; Q8_0 27,6 GB. Añadir 1,40 GB si se usa el proyector de vision Q4_K_M y 1,63 GB si se usa el drafter DFlash Q4_K_M.
- GPU recomendadas: Q4_K_M cabe en tarjetas de 24 GB (por ejemplo, RTX 4090 o RTX 3090); Q8_0 requiere 32 GB o mas (A100 40 GB, H100). El autor indica que Q4_K_S es para tarjetas de 16 GB.
- Cabe en GPU de consumo: si, con Q4_K_M en 24 GB y con Q4_K_S en 16 GB. Tambien es ejecutable en CPU, segun el autor.
- Opciones de despliegue: llama.cpp (llama-server, version b10353 o superior) con `-ngl 999 -ngld 999 -fa on --jinja`; el drafter DFlash solo funciona en llama-server, no en llama-cli. El autor incluye un script `deploy/serve.sh` y guia en `deploy/DEPLOYMENT.md`.
- Latencia y throughput: el drafter DFlash aporta aproximadamente 1,6x de velocidad de decodificacion con salida identica, segun el autor. No se publican numeros absolutos de tokens por segundo.
- Muestreo confirmado: temperatura 1,0, top_p 0,95, top_k 64 (valores de Meta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Abliterated-GGUF | 27,85 B (denso) | 131.072 | Apache-2.0 | GGUF | Build experimental con abliteration y vision |
| meta-models/Muse-Glimmer-30B | 30 B (denso) | 131.072 | Apache-2.0 | no disponible | Base original de Meta, con rechazo intacto |
| Muse-Glimmer-1.5-30B-DERISKED-GGUF | 30 B (denso) | no disponible | no disponible | GGUF | Version posterior publicada por Zapdev-Labs, recomendada por el autor |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Build marcada como EXPERIMENTAL por el autor: advierte de posibles fallos en decodificacion, coherencia, parseo de herramientas y servido bajo carga.
- La abliteration elimina el rechazo (0/450 en el benchmark del autor), lo que implica que el modelo no filtrara solicitudes dañinas; es responsabilidad del despliegue aplicar controles externos.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni calidad en lenguas distintas del ingles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad publicados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Meta y la modificacion de pesos es de Blackfrost-AI; conviene revisar los terminos del modelo base.
- El drafter DFlash solo opera bajo llama-server y requiere llama.cpp b10353 o superior; no funciona en llama-cli.
- Existe una version posterior (1.5 DERISKED) que el propio autor enlaza como recomendada, por lo que esta build puede considerarse obsoleta para produccion.
- El tamano del repositorio es de 337,2 GB por la escalera completa de cuantizaciones; descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-AI/Muse-Glimmer-30B-Abliterated-GGUF
- Modelo base BF16: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-30B-Abliterated-BF16
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Version posterior recomendada: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF
- Discusiones y reporte de fallos: https://huggingface.co/Blackfrost-AI/Muse-Glimmer-30B-Abliterated-GGUF/discussions
- Perfil del autor: https://x.com/Blackfrost_AI
