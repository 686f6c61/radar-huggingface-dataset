# ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2

## Resumen

Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2 es un paquete multimodal (texto e imagen) derivado de Qwen3.5-9B, cuantizado en 2 bits con representacion ternaria y preparado para Apple Silicon mediante la libreria MLX. Lo publica el usuario ahmedihamdy y combina dos piezas: el modelo base de Prism ML (`prism-ml/Ternary-Bonsai-2-9B-mlx-2bit`) con su torre de vision intacta, y un drafter de decodificacion especulativa de SpaceB Lab (`SpaceB-Lab/Qwen3.5-9B-DFlash2`) empaquetado en 4 bits.

El problema que resuelve es el de ejecutar un modelo de 9B con razonamiento y vision dentro de un presupuesto de memoria de 8 GB en Macs Apple Silicon, con un peso total en disco de 4,31 GB y un consumo de RAM activa de aproximadamente 3,2-4,5 GB. La innovacion principal es el uso de DFlash2, una decodificacion especulativa en bloque con arbol de borradores que acepta entre 3,05 y 4,96 tokens por pasada de verificacion, elevando el throughput de 46,8 tok/s en decodificacion simple hasta 102,8-171,6 tok/s sin perdida en la salida del modelo objetivo.

Es relevante ahora porque demuestra que la cuantizacion agresiva (2 bits ternarios) combinada con decodificacion especulativa permite inferencia local de un modelo de 9B con contexto nativo de 262.144 tokens en hardware de consumo, un escenario historicamente reservado a GPUs de datacenter o a modelos mucho mas pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) con torre de vision ViT en float16 y drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | 2 bits ternarios (target) y 4 bits (drafter DFlash2); codebooks Q8 para el selector |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros basado en Qwen3.5-9B, sobre el que se aplica una cuantizacion ternaria de 2 bits con el esquema `prism_hadamard_qwen35` de Prism ML (Bonsai 2). La torre de vision se conserva en float16 sin modificaciones respecto al modelo base, lo que permite entrada de imagen y texto. El paquete anade en el directorio `drafter/` un modelo auxiliar de SpaceB Lab (`Qwen3.5-9B-DFlash2`) comprimido a 4 bits, que ocupa 0,94 GB frente a los 2,74 GB en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. La innovacion tecnica destacable es la decodificacion especulativa DFlash2: en lugar de la prediccion secuencial de un token (MTP), emplea un arbol de borradores en bloque que permite verificar varios tokens por pasada, logrando 3,05-4,96 tokens aceptados por ronda. El motor de ejecucion es el de Astronomical, con un kernel Metal de 2 bits con registros ordenados. Se menciona tambien un MTP opcional de 0,13 GB, aunque el autor indica que la decodificacion secuencial de un token es mas lenta que la decodificacion simple sobre pesos densos de 2 bits (aproximadamente 67 tok/s), por lo que DFlash2 es la via recomendada.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion y explicacion de codigo, con ejemplos de Python asincrono con type hints en la model card.
- Comprension de imagenes (image-text-to-text): descripcion de diagramas y analisis visual mediante la torre ViT.
- Decodificacion especulativa acelerada con DFlash2, con salida 100% sin perdida respecto al modelo objetivo.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Modo conversacional.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documenta modo de razonamiento explicito con etiquetas think ni capacidades de audio.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar funciones Python con type hints y streaming a 144 tok/s (0,1 s hasta el primer token), integrándose en flujos de trabajo tipo Claude Code, Codex u OpenCode mediante el lanzador de Astronomical.
- Analisis de diagramas y capturas: al incluir torre de vision, permite describir diagramas de arquitectura o imagenes tecnicas desde terminal con la opcion `--image`.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, puede resumir o consultar repositorios de codigo, contratos o documentacion extensa sin troceado agresivo.
- Chat privado en local: al ejecutarse 100% en el dispositivo con 3,2-4,5 GB de RAM activa, es adecuado para entornos con requisitos de privacidad donde no se permite enviar datos a la nube.
- Prototipado en equipos de 8 GB: permite validar prompts, evaluar tareas de razonamiento y generar codigo en Macs base sin GPU dedicada.
- Servidor de API local: Astronomical expone una API local documentada, lo que permite servir el modelo a otras aplicaciones del mismo equipo.
- Generacion de codigo en pipelines de desarrollo: puede usarse como asistente en tareas de refactorizacion o generacion de tests, siempre que el contexto y las dependencias se gestionen manualmente, ya que no se documenta tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de throughput en Apple Silicon con el motor de Astronomical:

| Carga de trabajo | Decodificacion simple (1 token) | DFlash2 incluido | Tokens aceptados por ronda | Aceleracion |
|---|---:|---:|---:|---:|
| Codigo corto (T=0,7) | 46,8 tok/s | 171,6 tok/s (b=15) | 4,96 | 3,66x |
| Codigo corto greedy (T=0,0) | 48,4 tok/s | 153,7 tok/s (b=15) | 4,27 | 3,18x |
| Codigo largo 2K (T=0,7, 2 semillas) | 46,8 tok/s | 102,8 tok/s (b=7) · 99,8 tok/s (b=15) | 3,05-3,35 | 2,20x |

## Requisitos de hardware

- RAM activa estimada: 3,2-4,5 GB con chat y DFlash2 activos; el autor indica que el modelo cabe integramente en un limite de 8 GB.
- Tamano en disco: 4,31 GB (3,22 GB de objetivo, 0,94 GB de drafter 4 bits, 0,13 GB de MTP opcional y metadatos).
- GPU: exclusivamente Apple Silicon (se requiere macOS 14 o superior para Astronomical). No se documenta soporte para GPUs NVIDIA, AMD ni CUDA.
- Cabe en Macs de 8 GB y 16 GB de memoria unificada; no se especifican modelos concretos de chip (M1, M2, M3, M4).
- Opciones de despliegue: Astronomical (aplicacion de escritorio y CLI), con API local documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la libreria es MLX, por lo que el despliegue fuera del ecosistema Apple no esta soportado segun la informacion disponible.
- Throughput: 46,8-48,4 tok/s en decodificacion simple y 99,8-171,6 tok/s con DFlash2 segun carga; latencia hasta el primer token de 0,1 s en el ejemplo de chat mostrado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2 | 9B | 262.144 | 2 bits ternarios + drafter 4 bits | Apache 2.0 | Apple Silicon (MLX) |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B | No disponible | 2 bits ternarios | Apache 2.0 | Apple Silicon (MLX) |
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | No disponible | No disponible | No disponible (drafter en BF16 de 2,74 GB) | Apache 2.0 | No disponible |
| Qwen3.5-9B (modelo base implicito) | 9B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos citados en la propia model card, ya que no se dispone de datos de benchmarks ni de especificaciones completas de las alternativas. Frente al modelo base de Prism ML, este paquete anade la torre de vision (aunque el base ya la incluye segun el texto) y el drafter DFlash2, con una aceleracion de 2,2x a 3,66x en decodificacion.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se documenta multilingue.
- No hay benchmarks de calidad publicados, por lo que el rendimiento en razonamiento, codigo o matematicas no puede verificarse con datos.
- La cuantizacion ternaria de 2 bits puede degradar la precision respecto al modelo Qwen3.5-9B original; el autor solo garantiza que la salida de DFlash2 es sin perdida respecto al modelo objetivo ya cuantizado, no respecto al modelo original en BF16.
- Dependencia exclusiva de Apple Silicon y MLX: no es desplegable en GPUs NVIDIA ni en servidores Linux estandar.
- El recuento de parametros de 9B no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion no cuantificado; al ser un modelo pequeno y muy cuantizado, conviene validar salidas en tareas criticas.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base de los que deriva deben respetar tambien sus propias condiciones.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-9B-MLX-2bit-vision-DFLASH2
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Drafter (SpaceB Lab): https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Astronomical (web): https://getastronomical.com/
- Astronomical (GitHub): https://github.com/aosama/astronomical
- Astronomical (releases macOS): https://github.com/aosama/astronomical/releases/latest
- Astronomical (documentacion de API local): https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
