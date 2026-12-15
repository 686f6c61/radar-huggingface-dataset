# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt

## Resumen

Qwen4-35B-A3B-Korean-v2-Basalt es un ajuste fino experimental del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por Corpus-Lab y orientado a tareas de extraccion de evidencia documental en coreano, cumplimiento estricto de retenciones designadas y trazabilidad de historiales de revision. El modelo se distribuye en formato propietario `.basalt` con cuantizacion mixta MXFP8 y NVFP4, disenado especificamente para acelerar la inferencia en hardware NVIDIA Blackwell (DGX Spark GB10, RTX 5090, PRO 6000).

El ajuste se realizo en dos etapas (SFT y DPO) sobre el modelo base, con LoRA de 390 modulos y 46,4 millones de parametros entrenables sobre 1.479 pares y 93 pasos, seguido de una fusion en BF16. El repositorio incluye un harness de ejecucion propio (`basalt_ko_serve.py` v4.6) que expone una API compatible con OpenAI en un unico puerto, junto con scripts de arranque para Linux y Windows.

Su relevancia radica en que empaqueta en un unico archivo `.basalt` el modelo, DFlash 2, MTP y el codificador de vision, con velocidades medidas de 66,98 tok/s en NVFP4 y 57,02 tok/s en MXFP8 sobre DGX Spark GB10. Se trata de una version "pre-blind" (evaluacion sellada no medida) y experimental, con recomendaciones explicitas del autor de mantener el modelo base para codigo y prosa libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformer multimodal image-text-to-text) |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8, NVFP4 (formato `.basalt`); existe variante GGUF Q4_K_M en otro repo |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt v0.7.3+); variantes GGUF y Splash MLX en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer multimodal de tipo mixture-of-experts con 35B parametros totales y 3B activos. Sobre esa base, Corpus-Lab aplico un ajuste fino en dos fases: Stage 1 con SFT y Stage 2 con DPO, usando una configuracion LoRA `core_plus_router` de 390 modulos y 46,4 millones de parametros entrenables, sobre 1.479 pares de preferencia y 93 pasos de entrenamiento. Tras el ajuste se realizo una fusion en BF16 y posteriormente la conversion a los formatos `.basalt` (MXFP8 y NVFP4).

La innovacion tecnica principal es el empaquetado de DFlash 2 (decodificacion especulativa, referencia `incoai/Qwen4-35B-A3B-DFlash2` commit `c5a91526`), MTP (multi-token prediction) y el modulo de vision dentro de un unico archivo `.basalt`. Esto permite inferencia acelerada en Blackwell sin orquestar multiples artefactos. El repositorio incluye tambien un harness (`basalt_ko_serve.py` v4.6) con proxy OpenAI, perfil `document` con `temperature=0` por defecto y un guard opcional de higiene de prosa coreana (`--profile writing`) con 16 grupos de tests de seguridad y regresion.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Extraccion de evidencia documental con citas literales (verbatim grounding): el modelo esta optimizado para devolver fragmentos exactos del documento fuente.
- Cumplimiento estricto de retenciones designadas: devuelve la etiqueta coreana `확인 불가` ("no verificable") cuando no puede confirmar un dato, en lugar de especular.
- Trazabilidad de historiales de revision y rollback: identifica versiones vigentes frente a valores obsoletos.
- Comprension de imagenes y texto (`image-text-to-text`): el codificador de vision va embebido en el archivo `.basalt`.
- Salida estructurada en JSON con slots obligatorios y documentos individuales.
- Integracion con API compatible OpenAI mediante el harness incluido (`/v1` en puerto 18480).
- Decodificacion especulativa via DFlash 2 y multi-token prediction (MTP) para reducir latencia.
- Guard opcional de estilo para prosa coreana (`--profile writing`).
- No hay evidencia en la informacion disponible de soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Extraccion de clausulas con cita literal en contratos coreanos: el modelo devuelve fragmentos verbatim con precision del 99,44% en la evaluacion interna H1 Verbatim, lo que lo hace adecuado para pipelines legales donde se exige reproducir el texto fuente sin parafrasear.
- Revision de versiones de documentos regulatorios: con un 100% de precision en H5 Revision, puede integrarse en flujos de control de cambios para detectar valores obsoletos que hayan quedado en borradores.
- Asistencia a analistas con salida JSON estructurada: la tasa de exito en H1 Full (78,33% en el conjunto interno) permite usar el modelo como extractor de campos en pipelines automatizados con validacion posterior.
- Atencion en coreano con politica de "no inventar": el 100% de cumplimiento de la etiqueta `확인 불가` (H2 strict) lo hace util en chatbots de soporte donde alucinar un dato es peor que responder que no se sabe.
- Procesamiento de documentos escaneados o con imagenes: el pipeline `image-text-to-text` con vision embebida permite extraer informacion de PDFs con tablas o capturas sin un OCR separado.
- Despliegue en DGX Spark o RTX 5090 para prototipado rapido: el harness incluido expone una API OpenAI en un solo comando, util para entornos de investigacion con hardware Blackwell.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer MXFP8 y NVFP4 del mismo checkpoint BF16, sirve como banco de pruebas para medir el impacto de la cuantizacion en tareas de grounding.

## Benchmarks y rendimiento

Todos los datos provienen de evaluaciones internas del autor (`Hard/Dev v2.12`, guard OFF) sobre el mismo checkpoint BF16 `Step D-93` convertido a GGUF Q4_K_M, salvo las cifras de velocidad que son mediciones directas del artefacto `.basalt`.

| Metrica | Qwen4 base (Q4) | Season 1 | Season 2 (Step D-93) | Delta vs Season 1 |
|---|---:|---:|---:|---:|
| H1 Verbatim (cita literal) | 95,56% | 96,11% | 99,44% (179/180) | +3,33 pp |
| H1 Full (JSON por documento) | 61,67% | 71,67% | 78,33% (47/60) | +6,66 pp |
| H5 Revision (trazabilidad) | 92,5% | 95,0% | 100,0% (40/40) | +5,0 pp |
| H2 strict (`확인 불가`) | 17,5% | 100,0% | 100,0% (40/40) | 0 pp |
| H3 relacion / entidad | 100,0% / 92,5% | 95,0% / 93,75% | 100,0% / 85,0% | +5,0 / -8,75 pp |
| KorQuAD (EM / F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 | +2,16 / +2,45 pp |
| Belebele (libre / forzado) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% | +1,5 / +1,0 pp |
| LongSum (hechos / numerico) | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% | +7,41 / +11,11 pp |

Rendimiento de inferencia medido en DGX Spark GB10 (128 GB memoria unificada):

| Formato | Tamano | Velocidad media | TTFT | Carga | Live QA |
|---|---:|---:|---:|---:|---|
| NVFP4 | 32,02 GiB | 66,98 tok/s | 0,244 s | 11,3 s | H1 4/4, H2 3/3, H5 3/3 |
| MXFP8 | 57,62 GiB | 57,02 tok/s | 0,301 s | 18,8 s | H1 4/4, H2 3/3, H5 3/3 |

## Requisitos de hardware

- VRAM/memoria para NVFP4: 32,02 GiB (cabe en RTX 5090 de 32 GB con margen minimo; el autor reporta 96 GB Blackwell y RTX 5090 32 GB como estimaciones no medidas).
- VRAM/memoria para MXFP8: 57,62 GiB (requiere DGX Spark 128 GB o GPU Blackwell de 96 GB o superior).
- Hardware medido: DGX Spark GB10 con 128 GB de memoria unificada.
- Hardware objetivo adicional segun el autor: RTX 5090 (32 GB), PRO 6000 (96 GB), DGX Spark (128 GB).
- No cabe en GPUs consumer con menos de 32 GB en NVFP4.
- Despliegue: Basalt v0.7.3+ (Python 3.12+) con el harness `basalt_ko_serve.py` v4.6 incluido (Python 3.9+). No se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`; el autor recomienda la variante GGUF Q4_K_M para `llama.cpp` en entornos no Blackwell.
- Throughput: 66,98 tok/s (NVFP4) y 57,02 tok/s (MXFP8) en DGX Spark GB10. Latencia TTFT de 0,244 s y 0,301 s respectivamente.
- Tiempo de carga: 11,3 s (NVFP4) y 18,8 s (MXFP8).

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Hardware objetivo | Velocidad | Licencia |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B-Korean-v2-Basalt (este) | `.basalt` MXFP8/NVFP4 | 57,62 / 32,02 GiB | Blackwell (DGX Spark, RTX 5090, PRO 6000) | 57,02 / 66,98 tok/s | Apache 2.0 |
| Qwen4-35B-A3B-Korean-v2-GGUF | GGUF Q4_K_M | 30,64 GiB (+mmproj 586 MiB) | `llama.cpp` universal | no disponible | Apache 2.0 |
| Qwen4-35B-A3B-Korean-v2-Splash-8bit | Splash MLX 8-bit | 54,16 GiB | Apple Silicon 96 GB+ | 89,71 tok/s (M4 Max) | Apache 2.0 |
| Qwen4-35B-A3B-Korean-v2-Splash-4bit | Splash MLX 4-bit | 28,31 GiB | Apple Silicon 48-64 GB | 122,81 tok/s (M4 Max) | Apache 2.0 |

Las cuatro variantes comparten el mismo checkpoint BF16 `Step D-93` y la misma licencia Apache 2.0; se diferencian unicamente por el formato de empaquetado y el hardware objetivo. No se dispone de comparativa frente a modelos externos de tamano o tarea similar en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental y pre-blind: los conjuntos sellados `Blind-v2.0` y `Blind-Hard-v2.1` no se han abierto ni medido, por lo que las cifras publicadas corresponden a evaluaciones internas del autor.
- Solo cubre coreano e ingles; no hay datos de rendimiento en otros idiomas.
- Degradacion en vinculacion de entidades (H3): pasa de 93,75% en Season 1 a 85,0% en Season 2, con un 40% en la politica subordinada.
- El autor recomienda no usar este modelo para prosa libre (mejor Season 1) ni para codigo (mejor el modelo base sin ajustar).
- Requiere Basalt v0.7.3+ y, para el formato `.basalt`, hardware NVIDIA Blackwell; no es portable a GPUs no Blackwell sin recurrir a la variante GGUF.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y sus terminos aplican en cascada.
- Riesgo de alucinacion reducido en tareas de grounding, pero no eliminado: el modelo puede seguir generando contenido incorrecto fuera del dominio de documentos coreanos.
- El harness incluido expone una API OpenAI local en `127.0.0.1:18480`; el autor menciona hardening de seguridad, pero no se detalla su alcance.
- El repositorio ocupa 96,3 GB, pero solo es necesario descargar uno de los dos archivos `.basalt` segun el hardware.
- No hay evidencia de soporte de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Repositorio principal: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DFlash 2 (decodificacion especulativa): https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Runtime Basalt: https://github.com/jesdga95/basalt
