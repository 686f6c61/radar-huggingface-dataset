# EryriLabs/EryriLabs-cymraeg-4B-GGUF

## Resumen

EryriLabs-cymraeg-4B-GGUF es la version cuantizada en formato GGUF (Q8_0) del modelo EryriLabs/EryriLabs-cymraeg-4B, un ajuste fino de Gemma 4 E4B orientado al galés (cymraeg) desarrollado por EryriLabs, un proyecto independiente de hobby e investigacion abierto liderado por Dwain Barnes. El modelo resuelve la necesidad de generacion de texto conversacional de calidad en galés, un idioma minoritario con escasa representacion en los modelos base generalistas.

El repositorio distribuye un unico fichero GGUF de 8,7 GB, convertido con llama.cpp build b12019, pensado para ejecutarse en local mediante llama-server, llama.cpp u otros runtimes compatibles con GGUF. Los metadatos del Hub indican 8.134.102.314 parametros de pesos completos, y los idiomas declarados son galés (cy) e inglés (en). El repositorio tiene 434 descargas en el momento de redactar esta ficha.

La relevancia actual radica en que el autor publica resultados propios en CymraegBench v0.1 (57,46 global, 53,26 en razonamiento y 61,67 en galés práctico) obtenidos con este mismo fichero Q8_0, frente a 49,94 de "v4" en el mismo entorno. La licencia CC-BY-NC-4.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Gemma 4 E4B; detalles arquitectonicos de la base no disponibles) |
| Parametros totales | 8.134.102.314 (metadatos del Hub) |
| Parametros activos | No disponible (la model card no indica si la base es MoE) |
| Longitud de contexto | No disponible (el ejemplo de lanzamiento usa `-c 16384`) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | GGUF |
| Repositorio base | EryriLabs/EryriLabs-cymraeg-4B |
| Tamano del fichero | 8,7 GB (EryriLabs-cymraeg-4B-Q8_0.gguf) |
| Herramienta de conversion | llama.cpp b12019 |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 E4B, segun indica la model card, y se distribuye exclusivamente como cuantizacion Q8_0 convertida con llama.cpp b12019. La model card de este repositorio no detalla la arquitectura interna (atencion, capas, dimensiones), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO; remite al repositorio principal `EryriLabs/EryriLabs-cymraeg-4B` para esos datos.

La unica innovacion tecnica documentada en este repositorio es el proceso de cuantizacion a Q8_0 y el comando recomendado de despliegue (`llama-server -m ... --jinja --reasoning off -c 16384 -ngl 99`), que activa el modo conversacional mediante plantilla Jinja, desactiva el modo de razonamiento y descarga todas las capas en GPU (`-ngl 99`). No se mencionan tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en galés e inglés.
- Razonamiento en galés, medido por el autor con CymraegBench v0.1 (subpuntuacion de razonamiento: 53,26).
- "Galés práctico", categoria de evaluacion propia del autor (subpuntuacion: 61,67).
- Compatibilidad con endpoints inference-compatible (`endpoints_compatible` en los tags).
- Soporte de plantilla de chat Jinja (`--jinja` en el comando de ejemplo).
- Modo de razonamiento desactivable (`--reasoning off`); la model card no describe el formato de etiquetas think ni su comportamiento.
- Uso multilenguaje limitado a galés e inglés segun los metadatos.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso

- Generacion de texto conversacional en galés en local: desplegar el fichero Q8_0 con llama-server y consumirlo via API compatible con OpenAI para prototipos de chat en galés.
- Investigacion linguistica y evaluacion de modelos para lenguas minoritarias: usar el modelo como punto de partida en estudios comparativos sobre representacion del galés, dado el benchmark CymraegBench v0.1 publicado por el autor.
- Asistentes educativos no comerciales en galés: ejercicios de redaccion o conversacion en galés en entornos academicos, amparados por la licencia CC-BY-NC-4.0.
- Traduccion asistida ingles-galés en flujos internos no comerciales: aprovechando el soporte bilingue declarado (cy, en), siempre con revision humana por el riesgo de alucinacion.
- Banco de pruebas de cuantizacion Q8_0: validar rendimiento y calidad de GGUF Q8_0 frente al modelo base en fp16/bf16 en un entorno con llama.cpp b12019.
- Integracion en notebooks de investigacion con recursos GPU limitados: el fichero de 8,7 GB puede cargarse en GPU consumer de gama alta o en CPU con llama.cpp para experimentos no comerciales.
- Generacion de contenido editorial en galés con post-edicion humana: borradores de articulos o resenas en galés en proyectos personales o academicos sin animo de lucro.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card con este mismo fichero Q8_0 en un entorno local:

| Benchmark | Subpuntuacion | Resultado |
|---|---|---|
| CymraegBench v0.1 (global) | Global | 57,46 |
| CymraegBench v0.1 | Razonamiento | 53,26 |
| CymraegBench v0.1 | Galés práctico | 61,67 |
| CymraegBench v0.1 (comparativa) | v4, mismo setup | 49,94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 8,7 GB en disco; para cargar todas las capas en GPU (`-ngl 99`) se necesitan aproximadamente 9-10 GB de VRAM considerando overhead del contexto.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). Con 8 GB de VRAM no cabe la carga completa en GPU y se requeriria offload parcial a CPU.
- Cabe en GPU consumer: si, en modelos de 12 GB o superiores con cuantizacion Q8_0 y contexto moderado.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado en la model card), Ollama y otros runtimes compatibles con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Contexto de lanzamiento de ejemplo: 16.384 tokens (`-c 16384`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-4B-GGUF | 8.134.102.314 | No disponible (ejemplo con 16.384) | CymraegBench v0.1: 57,46 | CC-BY-NC-4.0 | Hugging Face (GGUF), 434 descargas |
| EryriLabs-cymraeg-4B (base) | 4B segun nombre; datos completos no disponibles | No disponible | No disponible en esta informacion | No disponible | Hugging Face |
| Gemma 4 E4B (modelo base) | No disponible | No disponible | No disponible | No disponible en esta informacion | No disponible |
| "v4" (referencia del autor) | No disponible | No disponible | CymraegBench v0.1: 49,94 | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de galés de terceros.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial; solo se permite uso no comercial. El autor indica que la razon se explica en el repositorio principal.
- Modelo publicado como proyecto personal de hobby e investigacion sin garantia de ningun tipo; el autor declina responsabilidad por uso, salidas o impacto en sistemas.
- Riesgo de alucinacion y salidas inexactas, incompletas o sesgadas: el autor advierte explicitamente de que no deben usarse salidas para decisiones de alto riesgo ni como consejo legal, medico o financiero.
- Cobertura idiomatica limitada a galés e inglés; el comportamiento en otros idiomas no esta documentado.
- No se documentan datos de sesgo ni de composicion del dataset de entrenamiento en este repositorio.
- La model card no especifica parametros activos ni detalles de arquitectura de Gemma 4 E4B; el numero de 8.134.102.314 parametros proviene de los metadatos del Hub y no coincide con la etiqueta "4B" del nombre, por lo que conviene verificar la arquitectura en el repositorio base.
- Al ser una cuantizacion Q8_0, puede existir una degradacion menor de calidad respecto al modelo base no cuantizado; no se documentan comparativas formales.
- Requiere llama.cpp b12019 o superior para garantizar compatibilidad con la conversion; versiones anteriores pueden no cargar el fichero correctamente.
- El modo de razonamiento se desactiva en el ejemplo (`--reasoning off`); no se documenta el formato de etiquetas think ni el rendimiento en modo razonamiento activo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B-GGUF
- Repositorio base: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-4B
- Sitio del autor (EryriLabs Welsh AI): https://asiant.ai/
- Herramienta de conversion (llama.cpp): no se enlaza URL en la model card; se cita build b12019.
