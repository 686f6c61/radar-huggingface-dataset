# magnitudedev/Qwen4-35B-A3B-Magnitude

## Resumen
Qwen4-35B-A3B-Magnitude es una coleccion de cuantizaciones elasticas del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con vision, publicada por magnitudedev para su runtime Magnitude. Ofrece cuatro variantes, de EQ1 (1 bit) a EQ4 (4 bits), que abarcan entre 6,5 GB y 19,2 GB de pesos activos, junto con un borrador especulativo DFlash2, un proyector de vision en BF16 y una tabla de n-gramas IQ4_NL compartida.

El problema que resuelve es el despliegue de un MoE multimodal de 35B parametros totales en hardware de consumo: la cuantizacion elastica reduce el trafico de decodificacion a entre 1,51 y 2,35 GB/token, y EQ4 iguala segun el autor al BF16 nativo en razonamiento y codigo usando un 25% menos de memoria por token que las cuantizaciones estandar de 4 bits.

Es relevante ahora porque demuestra una via practica de comprimir MoE con vision hasta 6,5 GB de pesos activos, aunque con una contrapartida importante: los formatos de tensor EQ1-EQ6 no son compatibles con llama.cpp estandar y requieren el runtime Magnitude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de mezcla de expertos (MoE) multimodal, con borrador especulativo DFlash2 y proyector de vision BF16 |
| Parametros totales | 35B (segun el identificador del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos segun el identificador); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EQ1, EQ2, EQ3, EQ4 (formatos propietarios de Magnitude); tabla de n-gramas IQ4_NL; proyector de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensores EQ1-EQ6 propietarios de Magnitude) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento, desde BF16 nativo, de Qwen4-35B-A3B, un MoE multimodal de la familia Qwen4. Sobre el modelo base se incorpora RadixArk/Qwen4-35B-A3B-Dflash2, un "drafter" para decodificacion especulativa que acelera la generacion, un proyector de vision mantenido en BF16 y una tabla de n-gramas IQ4_NL compartida que se transmite desde SSD en tiempo de ejecucion.

La innovacion principal son los formatos de tensor elasticos EQ1-EQ6: la misma arquitectura admite desde cuantizacion de 1 bit hasta 4 bits efectivos, con variantes que abarcan desde 6,5 GB (EQ1) hasta 19,2 GB (EQ4) de pesos activos y entre 1,51 y 2,35 GB/token de trafico de decodificacion. No se dispone de datos sobre composicion del dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base. El autor declara ajustes de generacion recomendados (thinking: temperatura 1.0, top_p 0.95, top_k 20; no-thinking: temperatura 0.7, top_p 0.80, top_k 20, presence_penalty 1.5) y niveles de esfuerzo de razonamiento xhigh, high, low y off.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento de varios pasos, con modo "thinking" y niveles de esfuerzo configurables (xhigh, high, low, off).
- Entrada de imagen y texto (image-text-to-text) mediante proyector de vision en BF16.
- Generacion de codigo y matematicas; el autor reporta evaluacion en AIME 2025 y GPQA-Diamond.
- Decodificacion especulativa integrada mediante el drafter DFlash2.
- Compatible con API estilo OpenAI y estilo Anthropic a traves de `magnitude serve`.
- Capacidades multilingues: no disponible (no se declara lista de idiomas).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente local multimodal en escritorio: con el runtime Magnitude Desktop, el modelo permite conversar sobre capturas de pantalla y documentos con entrada de imagen y texto, sin salir de la maquina, eligiendo la variante EQ1-EQ4 segun la VRAM disponible.
- Razonamiento y resolucion de problemas tecnicos en local: los niveles de esfuerzo de razonamiento (xhigh/high) y las etiquetas think permiten activar razonamiento extendido para tareas de matematicas o diagnostico, ajustando el coste computacional por consulta.
- Agentes de codigo conectados a IDE o CLI: el autor documenta conexiones de un clic con Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi y Cline, de modo que el modelo actua como backend local de esos agentes a traves de la API compatible.
- Servidor de inferencia en red interna: `magnitude serve` expone endpoints OpenAI y Anthropic en el puerto 10100, lo que permite sustituir llamadas a APIs en la nube por una instancia local en servidores headless o contenedores Docker.
- Clasificacion y analisis de imagenes por lotes: el pipeline image-text-to-text admite procesar imagenes acompanadas de instrucciones textuales para extraer informacion o describirlas en flujos automatizados.
- Despliegue con restricciones fuertes de memoria: en maquinas con poca VRAM, la variante EQ1 (6,5 GB de pesos activos, 1,51 GB/token de trafico) permite ejecutar un modelo MoE de 35B en lugar de recurrir a un modelo denso de menor tamano.
- Pruebas comparativas de cuantizacion: las cuatro variantes sobre el mismo modelo base permiten medir en una misma tarea la perdida de calidad de EQ1 a EQ4 y elegir el punto de la curva memoria/rendimiento para produccion.

## Benchmarks y rendimiento
La model card menciona evaluacion frente a BF16 nativo en AIME 2025 (30 x 4 = 120 rollouts), GPQA-Diamond (198 preguntas) y otras pruebas con `reasoning_effort="xhigh"`, pero la informacion proporcionada se corta antes de mostrar las cifras. Los unicos datos comparativos disponibles son las afirmaciones del autor: EQ4 iguala al BF16 nativo en razonamiento y codigo con aproximadamente un 25% menos de memoria por token que las cuantizaciones de 4 bits estandar.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra cerrada; el autor informa de pesos activos de 6,5 GB (EQ1), 10,6 GB (EQ2), 15,1 GB (EQ3) y 19,2 GB (EQ4). El espacio en disco, incluyendo la tabla de n-gramas, es de 18,4 GB, 22,6 GB, 27,2 GB y 31,3 GB respectivamente.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card remite a que la aplicacion muestra la colocacion de memoria y los tok/s estimados para el hardware del usuario.
- Cabida en GPU de consumo: no disponible de forma explicita; EQ1 (6,5 GB de pesos activos) y EQ2 (10,6 GB) son las variantes candidatas para GPU de consumo de 12-16 GB, pero no se confirma en la informacion.
- Opciones de despliegue: Magnitude Desktop (macOS, Windows, Linux), CLI `magnitude` (instalacion via script de shell o PowerShell), `magnitude serve` con API OpenAI y Anthropic en el puerto 10100, y Docker. No es compatible con llama.cpp estandar ni, por extension, con runtimes basados en llama.cpp como Ollama, al no cargar los tensores EQ1-EQ6. vLLM y TGI no se mencionan.
- Latencia y rendimiento: los tok/s estimados los calcula la aplicacion segun el hardware; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| Qwen4-35B-A3B-Magnitude | 35B totales / ~3B activos, cuantizado | No disponible | Apache 2.0 | Exclusivo Magnitude (GGUF con tensores EQ) |
| Qwen/Qwen4-35B-A3B (BF16 nativo) | 35B totales / ~3B activos | No disponible | No disponible | Ecosistema habitual (no detallado) |
| Cuantizaciones GGUF de 4 bits estandar | 35B / ~3B activos | No disponible | Segun el autor de la cuantizacion | llama.cpp y derivados |

Frente al BF16 nativo, Magnitude reduce el peso a entre el 19% (EQ4) y el 6,5% (EQ1) de los 31,3 GB de disco, pero pierde compatibilidad con el ecosistema llama.cpp. Frente a cuantizaciones GGUF de 4 bits estandar, el autor afirma un 25% menos de memoria por token con EQ4, aunque esa ventaja no es verificable con los datos disponibles. No se dispone de comparativa frente a modelos de otra familia.

## Limitaciones y advertencias
- Dependencia total del runtime Magnitude: llama.cpp estandar no carga los tensores EQ1-EQ6, lo que limita el despliegue a la aplicacion de escritorio, la CLI o un servidor Magnitude con Docker.
- Riesgo de alucinacion: inherente al modelo base (Qwen4-35B-A3B); no se aportan datos especificos de la cuantizacion.
- Perdida de calidad en cuantizaciones agresivas: el autor reconoce caida en problemas dificiles con EQ2 y menor rendimiento en razonamiento complejo con EQ1.
- La tabla de n-gramas se comparte y se transmite desde SSD, por lo que conviene confirmar que el almacenamiento tiene suficiente velocidad y que el espacio en disco (18,4-31,3 GB) esta disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Licencia Apache 2.0 en la ficha, pero el derecho de uso comercial de los formatos y del runtime Magnitude depende de las condiciones del proyecto, no detalladas.
- Las cifras de parametros 35B y A3B provienen del identificador del modelo; el contador de parametros de la ficha no esta verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/magnitudedev/Qwen4-35B-A3B-Magnitude
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del proyecto: https://github.com/magnitudedev/magnitude
- Descargas de la aplicacion: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Instalacion solo CLI: https://docs.magnitude.dev/installation/cli-only
- Instalacion con Docker: https://docs.magnitude.dev/installation/docker
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
