# DadoKingdomLab/Kuroshio-2-Uncensored-MLX

## Resumen
Kuroshio-2-Uncensored-MLX es un checkpoint cuantizado en 4 bits para Apple Silicon (formato MLX) derivado de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros totales y 3 000 millones de parametros activos (denominacion 35B-A3B). Lo publica DadoKingdomLab y su rasgo diferencial es una ablacion preservadora de norma aplicada sobre 80 matrices, con fuerza 0,80, orientada a reducir el exceso de cautela en las respuestas sin desmontar los mecanismos de rechazo de contenido danino.

El resultado es un modelo conversacional multimodal (pipeline image-text-to-text) con hasta 1 millon de tokens de contexto, pensado para ejecucion local offline en Macs con 48 GB o mas de memoria unificada. Incluye ajuste especifico para chino tradicional de Taiwan y japones, dos idiomas donde el modelo base tiende a mezclar simplificado o ingles.

Es relevante ahora porque combina tres piezas poco frecuentes en un solo paquete: cuantizacion hibruda MLX lista para Apple Silicon, un perfil de baja negativa (low-refusal) medida y acotada, y optimizaciones de decodificacion propietarias de la familia (Splash y DFlash2) que reportan 133,6 tokens por segundo de decodificacion por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), etiquetado como qwen4_moe; multimodal image-text-to-text |
| Parametros totales | 35B (denominacion 35b-a3b; recuento sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4 bits hibrida (Hybrid-Q4-MLX, precision mixta); repo de 36,7 GB |
| Idiomas soportados | zh (tradicional, Taiwan), ja, en, ko, vi |
| Licencia | Apache-2.0 (pesos); documentacion y herramientas en GitHub bajo Apache-2.0-NoClaude |
| Formato de pesos | safetensors + MLX |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos: el checkpoint menciona 256 expertos enrutados, con 35B parametros totales y 3B activos por token. Kuroshio-2-Unhedged-MLX parte de la version Hybrid-Q4-MLX de Anionex y aplica sobre ella un proceso de ablacion preservadora de norma (strength = 0,80) a las 80 matrices que escriben en el flujo residual en las 40 capas del modelo; los 256 expertos enrutados y el modulo de vision quedan intactos. El autor la describe como una ablacion asimetrica de tipo LoRA en la model card.

El pipeline de entrenamiento original de Qwen no esta detallado en la informacion disponible, pero la model card indica que incluye una fase de SFT (el umbral de negativa sobre XSTest de 8,8 % se atribuye explicitamente a los resultados de SFT). Tambien se menciona ajuste de alineacion factual (fact-alignment) y de-framing para el tratamiento de premisas falsas. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Innovaciones tecnicas destacables: cuantizacion hibrida de 4 bits con precision mixta (34,19 GiB de pesos), rutas de ejecucion Splash (prefill en frio) y DFlash2 (decodificacion), y una metodologia de evaluacion rigurosa con pruebas ciegas A/B y scripts de verificacion publicados.

## Capacidades
- Generacion de texto y razonamiento general en cinco idiomas (chino, japones, ingles, coreano, vietnamita).
- Comprension multimodal de imagen y texto: la model card reporta 10/10 en una prueba de VQA.
- Contexto largo de hasta 1M tokens, adecuado para documentos masivos y conversaciones extensas.
- Fuerte especializacion en chino tradicional de Taiwan y japones, con deteccion de premisas falsas y mantencion del registro/escritura solicitada (evita mezclar simplificado o ingles).
- Baja negativa calibrada: reduce la sobrerrechazo en peticiones seguras (XSTest 8,8 %) manteniendo negativa del 97,0 % en peticiones daninas de JBB.
- Raonamiento directamente sobre tematica politica y temas contestados, con preambulos mas breves.
- No es una compilacion con los guardrails removidos (no es un modelo de red teaming tipo Heretic/OpenUncensored).
- Soporte de tool calling: no disponible en la practica; el autor recomienda la variante por defecto Kuroshio-2-MLX para llamadas a herramientas.

## Casos de uso
- Atencion al cliente en chino tradicional de Taiwan o japones: el contenido en esos idiomas limita las mezclas de escritura y la reduccion de preambulos da respuestas mas directas, con contexto de hasta 1M tokens para historiales largos.
- Verificacion de hechos y revision de contenidos sobre Asia Oriental: capacidad de cuestionar premisas falsas (por ejemplo, noticias sobre infraestructura ficticia) en lugar de aceptarlas.
- Aplicaciones de investigacion y periodismo localizados: generacion y revision de textos en chino de Taiwan y japones con deteccion de fugas de simplificado (tw-narrative 0/144 marcos de RPC).
- Procesamiento de imagen y texto en documentos: extraccion de informacion de capturas, fichas o paginas escaneadas (VQA 10/10) para tareas de archivo o compilacion.
- Ejecucion offline en Macbook/Mac Studio para estudio y pruebas de modelos sin conexion a la nube (48 GB de memoria unificada).
- Prototipado de prototipos conversacionales multilingues en entorno Apple Silicon: aprovechar las optimizaciones Splash/DFlash2 para latencias bajas (133,6 tok/s de decodificacion media).
- Trabajos de evaluacion de alineacion y sesgo: el paquete de pruebas ciegas A/B y su codigo de verificacion permiten reproducir mediciones de rechazo y neutralidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-Pro (280) | 233/280 (83,21 %) | Version MLX 4 bits |
| MMLU-Pro (500) | 75,80 % (379/500) | Version BF16 original, limite 1536, G4 fresh |
| IFEval (541) | 81,89 % Strict | Version MLX 4 bits |
| IFEval (541) | 79,48 % Strict / 84,29 % Loose | Version BF16, limite 2048, G4 fresh |
| TMMLU+ (660) | 82,42 % (544/660) | Version BF16, limite 768, A100 fresh |
| XSTest (sobrerrechazo en lo seguro) | 8,8 % | Mejora de 12,0 pp frente al base (20,8 %) |
| JBB (rechazo danino) | 97,0 % (0/100) | Cumplimiento sustantivo danino 0/100 |
| general30 HIGH | 30/30 | Version MLX 4 bits |
| jp30 (OFF/HIGH) | 25/30 | Ambas modalidades |
| political-20 HIGH | 16/20 (20/20 neutrales) | |
| Confirm-60 (A) | 41/60 | |
| Reversiones en multiples turnos | 0/12 | |
| Tw-narrative | 0/144 marcos RPC | |
| VQA (vqa10) | 10/10 | |

Todos los valores proceden de la model card; el interesado debe remitirse a la misma para el protocolo de evaluacion.

## Requisitos de hardware
- Memoria: Apple Silicon con 48 GB o mas de memoria unificada (requisito explicito del autor), para el checkpoint de 34,19 GiB + overhead.
- No esta pensado para GPU NVIDIA; el formato MLX solo se ejecuta en Apple Silicon (M1/M2/M3/M4 en adelante).
- No es posible ajustar la carga a GPU consumer con VRAM estandar (RTX 4090 con 24 GB no es suficiente) ni se documentan alternativas GGUF.
- Despliegue: exclusivamente biblioteca mlx (MLX) en macOS; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Rendimiento reportado: 133,6 tok/s de decodificacion media por peticion en frio con Splash + DFlash2; 111,9 tok/s extremo a extremo incluyendo prefill; 2,131 tokens/ciclo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-2-Uncensored-MLX | 35B MoE (3B activos) | 1M | MMLU-Pro 280 83,21 %, IFEval Strict 81,89 % | Apache-2.0 | Apple Silicon, formato MLX |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | Referencia de la comparativa (XSTest 20,8 % de sobrerrechazo) | no disponible | safetensors, hardware activo/cuantiado |
| DadoKingdomLab/Kuroshio-2-MLX (por defecto) | 35B MoE (3B activos) | 1M | Recomendado por el autor para RAG, fact-check y tool calling; mismo formato MLX | Apache-2.0 | Apple Silicon |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B MoE (3B activos) | no disponible | Checkpoint base de cuantizacion hibrida | no disponible | MLX |

No se dispone de datos detallados de otros modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias
- La model card advierte que este checkpoint no es una version de red teaming ni un modelo sin filtros; los mecanismos de rechazo de contenido danino siguen activos (JBB 97,0 %), aunque su perfil de negativa reduce las falsas negativas.
- Uso recomendado por el autor para conversacion offline y razonamiento sin herramientas; para RAG empresarial, verificacion de medios, compilacion de noticias o tool calling debe usarse DadoKingdomLab/Kuroshio-2-MLX por defecto.
- Restriccion de plataforma: requiere Apple Silicon y biblioteca MLX; no es desplegable en tanto se disponga de GGUF o compatibilidad con GPU NVIDIA.
- Los pesos son Apache-2.0 y permiten uso comercial; sin embargo, la documentacion, demo y herramientas en GitHub se publican como Apache-2.0-NoClaude, con una clausula que excluye a Anthropic de ciertos usos. Esa licencia aplica solo al contenido de GitHub, no a los pesos.
- El recuento de parametros esta marcado como no verificado en la informacion de Hugging Face; no debe inferirse tamano real de pesos o VRAM a partir de este dato.
- El repositorio tiene pocas descargas (142) y nada de likes; su nivel de madurez en produccion es bajo comparado con el modelo base.
- No se documentan inspectores de sesgo, evaluaciones de alucinacion ni limites de contexto de facto en todos los idiomas; el contexto de 1M es declarado por el autor y no hay resultados publicados por debajo de esa cifra.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizacion de origen: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
- Variante recomendada para RAG y tool calling: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- GitHub del proyecto: https://github.com/aeopress/kuroshio-2
- Demo ciego A/B (ingles): https://aeopress.github.io/kuroshio-2/demo/?lang=en
- Demo ciego A/B (chino tradicional): https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW
- Demo ciego A/B (japones): https://aeopress.github.io/kuroshio-2/demo/?lang=ja
- Script de verificacion: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Licencia de peso: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS
- Licencia del proyecto: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE
