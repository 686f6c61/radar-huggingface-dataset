# ilovex86/Kimi-K3.1-Pro-EXL3

## Resumen

Kimi-K3.1-Pro-EXL3 es una cuantizacion EXL3 v3 en precision mixta (~1,96 bpw) del modelo multimodal Kimi-K3.1-Pro de Moonshot AI, publicado por el usuario ilovex86. El modelo base es un transformer hibrido de tipo LatentMoE con atencion KDA (Kimi Delta Attention) y Gated-DSA, con 2,83 billones de parametros y una ventana de contexto de 1.048.576 tokens. Esta version cuantizada esta disenada especificamente para ejecutarse en un cluster de 8 nodos NVIDIA DGX Spark (GB10, SM121, 128 GB de RAM unificada cada uno) interconectados por 100 GbE RoCE.

El objetivo de esta publicacion no es ofrecer una alternativa ligera, sino demostrar que un modelo de escala trillonaria puede servirse a contexto completo de 1M de tokens en hardware de consumo profesional. Para ello el autor incluye kernels SM121 personalizados, decodificacion especulativa DSpark-Block7 en MXFP8 y vision MoonViT-V2 en BF16. El repositorio ocupa 686,09 GiB en total y se distribuye pre-fragmentado en 8 shards (TP=8), con 87,997 GiB por nodo.

La relevancia actual radica en que documenta con mediciones de calidad (KL frente al modelo profesor nativo, Top-1 por dominio) y de rendimiento (throughput de decodificacion y prefill) el coste real de comprimir un modelo de 2,83T de parametros por debajo de 2 bits por peso. El autor advierte explicitamente de que la cuantizacion sub-2-bit no es sin perdidas respecto al checkpoint MXFP4 nativo de Moonshot (~1,52 TB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido KDA + Gated-DSA LatentMoE, multimodal (vision MoonViT-V2) |
| Parametros totales | 2,83 billones (2,83T) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 v3, precision mixta ~1,96 bpw; vision en BF16; decodificacion especulativa en MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro-license (Moonshot AI Kimi K3.1-Pro Modified MIT License) |
| Formato de pesos | safetensors (libreria exllamav3, sharding TP=8) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro emplea una arquitectura hibrida que combina atencion KDA (Kimi Delta Attention) con Gated-DSA (atención dispersa latente) dentro de un esquema LatentMoE. Esta ficha describe la cuantizacion, no el entrenamiento original: no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO aplicadas por Moonshot AI. El pipeline declarado es image-text-to-text, lo que confirma el caracter multimodal del modelo, con un codificador de vision MoonViT-V2 que en esta version se mantiene en BF16.

La innovacion tecnica de esta publicacion reside en la receta de cuantizacion EXL3 v3 y en las optimizaciones de serving. El autor reporta una reduccion del 26,3% en la divergencia KL generada respecto a su linea base v1 (de 0,02598 a 0,01915) manteniendo un 97,04% de Top-1 generado. Ademas incorpora decodificacion especulativa DSpark-Block7 en MXFP8, kernels SM121 especificos para GB10, colectivos FP32 exactos durante el prefill (con 0,0000 de deriva KL) y un indexador DSA en FP8 para la recuperacion en contexto largo.

## Capacidades

- Generacion de texto y razonamiento multi-dominio, con especial rendimiento medido en matematicas, razonamiento y agentes.
- Generacion de codigo, con soporte de modo no-think y modo thinking.
- Comprension de imagenes: OCR, conteo y analisis visual mediante MoonViT-V2 en BF16, con pruebas superadas a 952.823 tokens de contexto.
- Contexto largo extremo: certificacion de relleno hasta 1.048.576 tokens y recuperacion de aguja en pajar con 12 distractores y salto de 2 pasos, 12/12 superados.
- Capacidades multilingues: el desglose de calidad incluye un dominio multilingue con 97,51% de Top-1 generado.
- Capacidades agenticas: dominio agentico evaluado con 18.297 posiciones generadas y 97,02% de Top-1.
- Decodificacion especulativa integrada (DSpark-Block7 en MXFP8) para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentacion extensa: el modelo puede procesar contratos, expedientes o bases de codigo de cientos de miles de tokens en una sola pasada gracias a su ventana de 1M, con calidad de recuperacion verificada en el test de aguja en pajar.
- Procesamiento de imagenes en contexto largo: combinacion de OCR y conteo sobre imagenes insertadas en conversaciones de casi un millon de tokens, util para digitalizacion de archivos y auditoria documental.
- Asistentes de codigo en produccion: el modo no-think alcanza 33,72 tok/s en decodificacion de codigo, adecuado para autocompletado e integracion en pipelines de revision, aunque la latencia de prefill limita el uso interactivo en contextos muy grandes.
- Razonamiento matematico y analisis cuantitativo: el dominio de matematicas y razonamiento obtiene el mejor KL generado (0,01278) y 97,88% de Top-1, lo que lo hace apto para verificacion de calculos y analisis financiero asistido.
- Flujos agenticos de varios pasos: el dominio agentico mantiene 97,02% de Top-1 en 18.297 posiciones, adecuado para orquestacion de tareas con herramientas y planificacion multi-paso.
- Traduccion y atencion multilingue: el dominio multilingue muestra 97,51% de Top-1 generado, util para atencion al cliente y localizacion en varios idiomas.
- Despliegue en laboratorio o cluster propio: pensado para equipos con 8 nodos DGX Spark que necesiten servir un modelo frontera a contexto completo sin depender de API externa.

## Benchmarks y rendimiento

Calidad frente al modelo profesor nativo (puerta de 64 filas, 131.008 posiciones, 70.464 generadas):

| Checkpoint | Tamano/nodo | KL generado | Top-1 generado | Top-5 generado | KL global | Top-1 global | CVaR99 | dNLL generado |
|---|---|---|---|---|---|---|---|---|
| pack-k31 (v1 base) | 87,66 GiB | 0,02598 | 95,96% | 99,59% | 0,06135 | 93,30% | 1,565 | +0,00926 |
| pack-k31-v3 (receta base) | 88,00 GiB | 0,01916 | 97,06% | 99,63% | 0,05082 | 94,64% | 1,346 | +0,00249 |
| pack-k31-v3 + Speed v3+v4 | 88,00 GiB | 0,01915 | 97,04% | 99,62% | 0,05070 | 94,68% | 1,349 | +0,00232 |

Desglose por dominio (pack-k31-v3 + Speed v3+v4):

| Dominio | Filas | Posiciones generadas | KL generado | Top-1 generado | CVaR99 | KL global | Top-1 global |
|---|---:|---:|---:|---:|---:|---:|---:|
| Matematicas y razonamiento | 8 | 8.430 | 0,01278 | 97,88% | 0,765 | 0,01821 | 97,13% |
| Multilingue | 8 | 11.111 | 0,01268 | 97,51% | 0,902 | 0,03651 | 95,68% |
| Agentico | 15 | 18.297 | 0,01139 | 97,02% | 0,751 | 0,05980 | 94,26% |
| Codigo | 11 | 10.198 | 0,04313 | 96,85% | 2,749 | 0,10224 | 92,77% |
| Chat | 14 | 22.428 | 0,02017 | 96,60% | 1,260 | 0,02919 | 95,58% |
| Documentos largos (solo prompt) | 8 | 0 | no aplica | no aplica | no aplica | 0,04710 | 93,04% |

Rendimiento de serving (8x DGX Spark, TP=8, 100 GbE RoCE, concurrencia 1):

| Carga | Resultado medido |
|---|---|
| Decodificacion de codigo (no-think, T=0,6 / T=0,0) | 33,72 / 33,44 tok/s |
| Decodificacion de chat (no-think, T=0,0 / T=0,6) | 25,91 / 20,52 tok/s |
| Decodificacion agentica / prosa / copy-edit | 27,01 / 19,82 / 48,34 tok/s |
| Prefill frio (8k / 16k / 32k) | 341,8 / 339,8 / 337 tok/s |
| Prefill sin cache (16k / 43k) | 336,3 / 334,7 tok/s |
| Relleno de contexto 1M | PASS (1.018.497 tokens), 0 pausas termicas |
| Aguja en pajar adversarial (12 distractores, 2 saltos) | 12/12 PASS, 0 errores |
| Vision MoonViT-V2 (5 pruebas + 950k contexto) | 5/5 + 952.823 PASS |

## Requisitos de hardware

- VRAM/RAM unificada: 87,997 GiB por nodo en 8 nodos, 686,09 GiB en total; requiere el cluster completo para servir el modelo con contexto de 1M.
- GPU objetivo: NVIDIA DGX Spark (GB10, SM121) con 128 GB de memoria unificada por nodo; no esta disenado para GPU consumer convencionales tipo RTX 4090.
- Interconexion: 100 GbE RoCE entre nodos, con colectivos FP32 exactos durante el prefill.
- No cabe en una unica GPU consumer ni en una unica GPU de datacenter convencional; el requisito es un cluster de 8 nodos DGX Spark.
- Opciones de despliegue: exllamav3 con kernels SM121 personalizados; la model card menciona tambien vLLM como tag, pero la receta verificada es la del repositorio del autor.
- Throughput medido: 33,72 tok/s en decodificacion de codigo, 25,91 tok/s en chat, y prefill sostenido en torno a 335-342 tok/s hasta 43k de contexto.
- Temperatura de operacion reportada: 60-70 C de GPU, sin pausas termicas durante el relleno de 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-EXL3 (esta ficha) | 2,83T (cuantizado a ~1,96 bpw) | 1.048.576 | safetensors EXL3, TP=8 | kimi-k3.1-pro-license | Hugging Face, 686,09 GiB |
| moonshotai/Kimi-K3.1-Pro (base) | 2,83T | 1.048.576 | MXFP4 (~1,52 TB) | kimi-k3.1-pro-license | Hugging Face |
| ilovex86/Kimi-K3-EXL3 (hermano) | no disponible | no disponible | safetensors EXL3 | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de la competencia en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- La cuantizacion sub-2-bit no es sin perdidas: el autor advierte de posibles errores de token-flip o de precision en salidas complejas de horizonte largo frente al checkpoint MXFP4 nativo.
- El dominio de codigo es el mas afectado: KL generado de 0,04313 y CVaR99 de 2,749, muy por encima del resto de dominios.
- Requiere hardware muy especifico (8x DGX Spark con SM121 y RoCE de 100 GbE); no es desplegable en infraestructura convencional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- La licencia kimi-k3.1-pro-license es una licencia modificada de Moonshot AI; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- El rendimiento medido es con concurrencia 1; no se han publicado datos de throughput con lotes concurrentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilovex86/Kimi-K3.1-Pro-EXL3
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Receta de serving y kernels SM121: https://github.com/paul-loerch/Kimi-K3.1-Pro-EXL3-8x-DGX-Spark
- Paper tecnico de optimizaciones EXL3 v3: https://github.com/paul-loerch/presentations/blob/main/paper-braindump/exl3-optimizations.pdf
- Cuantizacion hermana Kimi-K3: https://huggingface.co/ilovex86/Kimi-K3-EXL3
