# Axyndra-Research/gemma-4-E2B-skyfall-v1.5

## Resumen
Gemma-4-E2B-skyfall-v1.5 es un bundle `.litertlm` de 4 bits INT4 derivado de `google/gemma-4-E2B-it-qat-q4_0-unquantized` mediante ajuste fino supervisado orientado a computer use, GUI grounding y enrutado de tareas de escritorio. Lo publica la organizacion Axyndra-Research y su objetivo manifiesto es ofrecer compatibilidad byte-a-byte con el runtime upstream `PycKamil/skyfall` (Windows DX12/ML Drift sobre GPU y XNNPACK sobre CPU) con una ventana de 4.096 tokens.

El modelo parte de la familia Gemma 4 en su variante E2B (eficiente, 2B), en la que se han entrenado 205 capas lineales del decodificador de texto mediante LoRA dual con cuantizacion consciente (QAT) en bloques de 32 pesos para el formato `dynamic_wi4b32_afp32`. El resultado es un paquete de 2.815.688.704 bytes (~2,62 GiB) que incluye codificador de vision cuantizado a int8 (`dynamic_wi8_afp32`) con un presupuesto de 280 tokens o 2.520 parches, tarea `image_text_to_text` y un maximo de 4.096 tokens.

Su relevancia se apoya en metricas propias sobre grounding de GUI (53,5 % de `ground_200`, 96,7 % en enrutado natural, 100 % de recall en el juez `SO_40` con 0 % de falsos positivos y 284,1 ms de latencia mediana en una RTX 4060 Laptop DX12), con datos descargables en el directorio `benchmarks/` del repositorio. Antes de citarlo conviene tener en cuenta que el autor declara 0 descargas y 0 likes y que la comparativa contra el modelo de referencia se realizo entre plataformas y conjuntos de datos distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de vision) derivado de Gemma 4 E2B; cuantizacion en bloques y empaquetado LiteRT-LM |
| Parametros totales | No disponible con prefijo numerico; la variante E2B corresponde a la clase "E2B" de 2B y el bundle INT4 pesa 2.815.688.704 bytes (~2,62 GiB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (`max_num_tokens=4096`, `cache_length=32771`, `prefill_lengths=[128, 1024]`) |
| Tipos de cuantizacion | INT4 en bloques de 32 (`dynamic_wi4b32_afp32`) para texto/PLE; evaluación `dynamic_wi8_afp32` (INT8) para el codificador de vision; existe variante BF16 separada sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Gemma (`license: gemma`) |
| Formato de pesos | `.litertlm` (target `cpu_gpu`, tarea `image_text_to_text`, embedder y pesos externalizados); la variante BF16 publicada de forma separada no detalla este campo |

## Arquitectura y entrenamiento
El modelo se construye sobre `google/gemma-4-E2B-it-qat-q4_0-unquantized`, una variante de Gemma 4 E2B alineada con cuantizacion consciente de 4 bits. El bundle final aplica receta `dynamic_wi4b32_afp32` (valores en `[-8, 7]`, bloque de 32, factor de escala en BF16 con conversiones a FP16 y FP32) al decodificador de texto y a los embeddings de PLE, y `dynamic_wi8_afp32` al codificador de vision, con presupuesto de 280 tokens de vision (2.520 parches). Se desactiva el codificador de audio (`export_audio_encoder=False`) y se externalizan embedder y pesos.

El ajuste se realizo en tres fases. La fase 1 (`SKYFALL-E003 v1.3`) aplico LoRA dual de rango 32 y alpha 64 unicamente sobre 205 lineales de atencion y MLP del decodificador de texto, con 28.902 ejemplos descontaminados de plataformas cruzadas (macOS y Windows, de UIA a AX). La fase 2 (`SKYFALL-E004 v1.4`) mantuvo `lambda_cat=1.0`, ejecuto cuantizacion simulada STE exacta para `dynamic_wi4b32_afp32` y mezclo pesos con `alpha=0.25`. La fase 3 (`SKYFALL-E005 v1.5`, `lambda=0.75`) duro 150 pasos con LoRA de rango 32 y alpha 64 bajo `fake_wi4b32`, destilacion de un profesor BF16 `W_v14` sin VRAM adicional y mezcla de datos: 44 % de grounding `Screen2AX-Task`, 25 % de enrutado con perdida de margen y 19 % de `second_opinion` con perdida asimetrica de odds logaritmicas (objetivo seguro <= -11.5, arriesgado >= -1.5).

## Capacidades
- Generacion de texto a partir de imagen y texto (`image-text-to-text`), con grounding de elementos de interfaz sobre capturas de escritorio.
- Grounding de GUI: predicion de coordenadas normalizadas en escala `/1000`; el autor reporta aciertos con tolerancias de 10, 25 y 50 sobre 1000.
- Enrutado de intenciones en lenguaje natural hacia acciones de escritorio ("natural routing"); 29/30 en `natural_test`.
- Juez de segundo arbitraje (`second_opinion`) con decision binaria basada en margen de odds logaritmicas; 40/40 con gap de +5,92 logits en INT4 y +19,88 en BF16.
- Soporte de tareas de control tipo computer use (p. ej. recargar, abrir descargas) mediante el formato de salida esperado por el runtime Skyfall.
- Capacidad multimodal de vision limitada a 280 tokens de imagen (2.520 parches) por inferencia y sin codificador de audio en este bundle.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues: no disponible (no se declara lista de idiomas).
- Modo de razonamiento extendido: no disponible.

## Casos de uso
- Automatizacion de escritorio en Windows: el runtime Skyfall usa el modelo para localizar controles en capturas (grounding) y decidir la siguiente accion; con 4.096 tokens de contexto entran capturas y un historial corto de acciones.
- Sistemas de agentes con arbitraje de seguridad: el juez `second_opinion` concentra los margenes en dos bandas extremas, con un hueco de +5,92 logits en INT4 y de +19,88 en BF16, lo que permitiria bloquear acciones consideradas arriesgadas antes de ejecutarlas.
- Enrutado de peticiones en lenguaje natural a comandos de aplicacion ("open downloads", "reload" y similares) dentro de un asistente de escritorio para usuarios no tecnicos.
- Despliegue con CPU y GPU heterogeneas: el bundle admite `target=cpu_gpu` y cuantizacion en int8; si no hay GPU DX12, XNNPACK CPU cubre la inferencia (aunque con mayor latencia).
- Prototipado de control remoto de aplicaciones en portales de RRHH o de soporte: el formato de salida de coordenadas normalizadas por mil se integra directamente con clics simulados.
- Linea base de investigacion en sistema propio de navegador y escritorio: el autor publica la mezcla de datos, las configuraciones de LoRA y los JSON de resultados, lo que permite reproducir el ajuste sobre la variante BF16.
- Evaluacion de tecnicas de LoRA con cuantizacion consciente (QAT) propia: la receta publica de tres fases, con un profesor BF16 y una mezcla que prioriza la perdida de margen en `second_opinion`, sirve de ejemplo de ajuste con QAT.
- Testing de regresion en aplicaciones GUI: los conjuntos `data_v13` (75 de ventana y 125 de escritorio completo) pueden utilizarse como referencia para medir perdidas al cuantizar.

## Benchmarks y rendimiento
Los datos provienen de mediciones del autor con decodificacion codiciosa (`top_k=1`, `temperature=0.0`) en una RTX 4060 Laptop con DX12, sobre `data_v13` (75 capturas de ventana y 125 de escritorio completo y de 200 ejemplos en `ground_200`). No son mediciones independientes.

| Modelo | `ground_200` ↑ | win / 75 | desk / 125 | `mean_l2` ↓ | `parsed` | `SO_40` (TP/FP/TN/FN, gap) | `natural_test` ↑ | `everyday` ↑ | `med_ms` ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base stock INT4 (`v280`) | 45/200 (22,5 %) | 22/75 | 23/125 | 0,2011 | 189/200 | 20/20/0/0 (100 % FPR, -2,33) | 15/30 (50,0 %) | 7/11 (63,6 %) | 639,1 ms |
| Kamil `v1.1` (referencia CoreAI) | 96/200 (48,0 %) | — | — | — | — | 85 % (rec=0,85, 5 % FPR) | 25/30 (83,3 %) | No disponible | No disponible |
| Axyndra `v1.3` INT4 (`v280`) | 92/200 (46,0 %) | 43/75 | 49/125 | 0,1653 | 199/200 | 20/1/19/0 (5 % FPR, +2,62) | 23/30 (76,7 %) | 9/11 (81,8 %) | 707,0 ms |
| Axyndra `v1.4 α=0.25` INT4 | 103/200 (51,5 %) | 48/75 | 55/125 | 0,1538 | 200/200 | 20/2/18/0 (10 % FPR, +4,05) | 23/30 (76,7 %) | 10/11 (90,9 %) | 348,6 ms |
| Axyndra `v1.5 λ=0.75` INT4 | 107/200 (53,5 %) | 47/75 | 60/125 (48,0 %) | 0,1432 | 200/200 | 20/0/20/0 (0,0 % FPR, +5,92) | 29/30 (96,7 %) | 9/11 (81,8 %) | 284,1 ms |
| Axyndra `v1.5 λ=0.75` BF16 ref | No disponible | No disponible | No disponible | No disponible | No disponible | 20/0/20/0 (0,0 % FPR, +19,88) | 29/30 (96,7 %) | 10/11 (90,9 %) | No disponible |

Datos adicionales del autor: falsos negativos por presente en `ground_200` de 10/1000 (57,5 %), 25/1000 (59,5 %) y 50/1000 (64,0 %); perplejidad `WT2` de 19,167 en simulado `wi4b32` y 17,567 en BF16 puro; aceleracion de 2,49x de la latencia mediana de `v1.3` a `v1.5`.

## Requisitos de hardware
- Tamano de pesos: el fichero entregado pesa 2,815 GB (~2,62 GiB), con pesos y embedder externalizados; la variante BF16 pesa mas y solicita 1.413 tensores congelados identicos a la base.
- VRAM: no se publica una cifra minima ni maxima. Con la cuantizacion INT4 en bloques de 32 y el codificador de vision en INT8 se espera un consumo en el orden de los pocos gigabytes, coherente con el entorno de prueba (RTX 4060 Laptop).
- GPU recomendadas: la unica documentada es una GPU capaz de DX12 con ML Drift (RTX 4060 Laptop); la build se exporta tambien para CPU XNNPACK y, segun el autor, existe una variante BF16 para compilacion Core AI ANE en macOS con Apple Silicon.
- Encaje en GPU de consumo: si, segun la medicion del autor en una RTX 4060 Laptop con DX12; no se ofrecen datos detallados para otras GPU de consumo y, por tanto, no se puede citar una tabla de modelos compatibles.
- Despliegue: el formato es `.litertlm` con `target=cpu_gpu`, disenado para el runtime Skyfall en Windows (`%LOCALAPPDATA%\Skyfall\models\gemma-4-E2B-skyfall.litertlm` o las variables `--model` y `SKYFALL_MODEL_PATH`); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 284,1 ms en `ground_200` con la configuracion indicada; no se publica throughput en tokens por segundo ni uso de memoria pico.

## Comparativa con modelos similares

| Modelo | Clase / tamano | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra `gemma-4-E2B-skyfall-v1.5` (INT4) | Gemma 4 E2B restrictivo a grounding, bundle 2,62 GiB | 4.096 | Gemma | `ground_200` 53,5 %, `SO_40` 100 % recall y 0 % FPR, `natural_test` 96,7 %, 284,1 ms | Hugging Face, LF/pyTorch por confirmar; autor referencia ruta general |
| Kamil `v1.1` (referencia CoreAI) | Adaptacion sobre la misma base | No disponible | Gemma | `ground_200` 48,0 %, `natural_test` 83,3 %, `SO_40` 85 % recall y 5 % FPR | Runtime distinto (macOS, Apple Core AI ANE); separacion de datos distinta |
| Base stock Gemma 4 E2B it (INT4) | Modelo general de texto e imagen | 4.096 en el bundle | Gemma | `ground_200` 22,5 %, `natural_test` 50,0 %, `everyday` 63,6 % | Referencia publica dentro del mismo bundle y runtime |
| Axyndra `gemma-4-E2B-skyfall-v1.4` (INT4) | Version previa con `alpha=0.25` | 4.096 segun la receta del bundle | Gemma | `ground_200` 51,5 %, `SO_40` 20/2/18/0, latencia 348,6 ms | Hugging Face segun el autor |

## Limitaciones y advertencias
- Las cifras estan medidas por el propio autor, no por un tercero, y el repositorio presenta 0 descargas y 0 likes a la fecha, lo que reduce la evidencia externa.
- La comparativa contra Kamil `v1.1` no es homogenea en plataforma ni en datos: las cifras del rival son referencias Apple CoreAI en macOS con una particion de 109 ventanas y 91 escritorios, mientras que estas se midieron en Windows DX12 con 75 ventanas y 125 escritorios.
- Solo se documenta una evaluacion binaria y en un idioma concreto (ingles en los ejemplo, aunque la lista de idiomas no se detalla); dialecos, otros idiomas y resoluciones de pantalla extremas quedan fuera de las pruebas publicadas.
- Generacion espontanea no cubierta: los datos encubren tareas de grounding, enrutado y juez de riesgo; no se documenta capacidad de instruccion general ni de codigo o matematicas.
- El modelo puede alucinar coordenadas en la situacion de que el grounding falle. El documento incluye ejemplos concretos de fallo: `everyday` INT4 (9/11) falla en "reload" y "open downloads"; `natural_test` (29/30) falla en "Find the python packaging guide on read the docs."
- La dependencia de la arquitectura de bloque y del runtime es alta: el bundle `.litertlm` no es importable en PyTorch directamente, lo que limita la portabilidad. La variante BF16 es un repositorio aparte.
- Limitacion de licencia: la licencia Gemma implica obligaciones de uso, redistribucion y notificacion; el uso comercial exige revisar los terminos vigentes en el ecosistema Gemma, y no se indica que se haya ejecutado auditoria legal sobre el ajuste derivado.
- El codificador de audio esta desactivado (`export_audio_encoder=False`) y el presupuesto de vision es fijo (280 tokens), lo que limita aplicaciones con capturas de alta densidad o audio.
- Sin datos de diversidad de idiomas ni de sesgos demograficos; los resultados de `second_opinion` con 40 casos tienen poder estadistico muy limitado para certificar margenes.

## Enlaces
- [Hugging Face: Axyndra-Research/gemma-4-E2B-skyfall-v1.5](https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5)
- [Hugging Face: variante BF16](https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5-BF16)
- [Modelo base: google/gemma-4-E2B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized)
- [Runtime de referencia: PycKamil/skyfall](https://github.com/PycKamil/skyfall)
- [Directorio de resultados brutos en el repositorio: ./benchmarks/](https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5/tree/main/benchmarks)
