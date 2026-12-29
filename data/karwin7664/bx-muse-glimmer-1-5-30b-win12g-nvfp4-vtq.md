# karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ

## Resumen
BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ es un paquete GGUF cuantizado del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4, publicado por el usuario karwin7664 y orientado a ejecutar un modelo denso de 30B en GPUs de consumo Blackwell (sm_120a) con 12 GB de VRAM, incluso bajo Windows con WDDM. El paquete incluye dos variantes de pesos y un modelo borrador (drafter) de decodificación especulativa DFlash-2, diseñados para caber íntegramente en la VRAM de una RTX 5070 de 12 GB.

No es un modelo nuevo entrenado desde cero: se trata de una receta de cuantización con VTQ (cuantizador de vectores/rejillas GGUF v3 sin calibración) y NVFP4 que reduce un modelo base a 2,94-3,22 bits efectivos por peso (bpw) manteniendo el throughput de Tensor Cores nativos. Su relevancia actual radica en que permite ejecutar un modelo de casi 28.000 millones de parámetros con 0 % de desbordamiento a CPU/PCIe en GPUs de 12 GB, algo que los formatos GGUF convencionales no suelen conseguir sin perder mucha calidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas de atencion y FFN, segun la receta del paquete) |
| Parametros totales | 27.854.794.241 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con VTQ (T3, T3P5, T2P5) y NVFP4 en embeddings |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3) |

## Arquitectura y entrenamiento
El modelo subyacente es Muse-Glimmer-1.5-30B-NVFP4, un transformer denso de aproximadamente 27,85 mil millones de parametros que en este repositorio se distribuye en formato GGUF con cuantizacion hibrida VTQ + NVFP4. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO; la model card solo describe el proceso de cuantizacion posterior sobre el modelo base ya existente.

La innovacion tecnica del paquete reside en la receta de cuantizacion y en el motor de ejecucion. El archivo principal `win12g` aplica NVFP4 a los embeddings, VTQ_T3P5 a la cabeza de salida y VTQ_T3 a las 52 capas de atencion y FFN, con un componente efectivo de 3,22 bpw y una calidad medida de SQNR 16,18 dB. La variante `win12g_dflash` rebaja a VTQ_T2P5 las FFN locales (2,94 bpw, SQNR 15,24 dB) para dejar margen a un drafter DFlash-2 de 5 capas y batch 16, cuantizado a VTQ_T3, que habilita decodificacion especulativa "lossless" dentro de un presupuesto de 10,53 GiB de VRAM.

## Capacidades
- Generacion de texto y conversacion multilingue (ingles y coreano declarados, con etiqueta multilingue).
- Razonamiento y generacion de codigo: capacidades inferidas por el modelo base, no verificadas mediante benchmarks publicados en la informacion disponible.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido en el repositorio, con hasta 295,9 tok/s declarados en RTX 5060 Ti.
- Ejecucion 100 % en VRAM bajo Windows WDDM en GPUs de 12 GB, sin desbordamiento a CPU.
- Compatibilidad declarada con los motores CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y sus variantes MoE mediante puentes NVFP4 a FP8/QMMA.
- Soporte de tool calling, modo de razonamiento y capacidades agenticas: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local en estaciones de trabajo con RTX 5070 de 12 GB: el paquete permite ejecutar un modelo de ~28B con 0 % de desbordamiento a CPU, ideal para desarrolladores que quieren un modelo grande en su equipo personal sin servidor externo.
- Despliegue bajo Windows con WDDM: los dos GGUF estan calibrados para los ~10,5-10,8 GiB de VRAM utilizable bajo Windows, evitando el toreo tipico de memoria compartida que degrada la latencia.
- Servicios de generacion de texto en ingles y coreano: el modelo soporta ambos idiomas de forma nativa, adecuado para productos dirigidos a mercados anglofonos y coreanos.
- Pipeline de decodificacion especulativa de baja latencia: la variante `win12g_dflash` con el drafter DFlash-2 permite hasta 295,9 tok/s en GPUs de 12 GB, util en asistentes interactivos donde la latencia de primera respuesta importa.
- Prototipado con CUDAXceed y sus forks: la arquitectura `sm_120a` es compatible con la familia de motores BlackwellXceed-Dense y con puentes para Ada Lovelace y Hopper (NVFP4 a FP8 QMMA), lo que abre escenarios de portabilidad.
- Integracion en aplicaciones de escritorio con presupuesto de 12 GB: el archivo `win12g` a 9,73 GiB deja margen para el contexto y el sistema operativo, siendo util en aplicaciones offline o con requisitos de privacidad estricta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

La unica medicion publicada corresponde al throughput de generacion en una RTX 5060 Ti (448 GB/s) con el paquete `Win12G-DFlash + DFlash-2 VTQ_T3` (10,53 GiB totales): hasta 295,9 tok/s. El autor estima que en una RTX 5070 (672 GB/s, 1,50x mas ancho de banda) el rendimiento de decodificacion se escala hasta ~1,4-1,5x.

## Requisitos de hardware
- VRAM estimada: 9,73 GiB para `win12g` (high-Q puro), 8,82 GiB para `win12g_dflash` (target) y ~1,15 GiB para el drafter DFlash-2; combinado el paquete especulativo ocupa 10,53 GiB.
- GPU objetivo declarada: RTX 5070 12 GB (sm_120a) bajo Windows WDDM (~10,5-10,8 GiB de VRAM utilizable).
- GPUs compatibles declaradas: Blackwell B200, B300 Ultra, RTX PRO 6000, RTX 50 y DGX Spark (nativo); Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) y Hopper (H100, H200, GH200) mediante puentes NVFP4 a FP8/QMMA.
- Cabe en GPU de consumo: si, en RTX 50 de 12 GB o superiores; para 16 GB existe la variante `BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ`.
- Opciones de despliegue: motores CUDAXceed, BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y sus variantes MoE; el paquete GGUF tambien podria cargarse con herramientas GGUF estandar, aunque la receta VTQ/NVFP4 esta pensada para el stack de CUDAXceed.
- Latencia y throughput: hasta 295,9 tok/s medidos en RTX 5060 Ti con decodificacion especulativa; el autor estima ~1,4-1,5x en RTX 5070.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ (este) | 27,85B | No disponible | GGUF (VTQ + NVFP4) | Apache-2.0 | Hugging Face; motores CUDAXceed |
| BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ | 27,85B | No disponible | GGUF (NVFP4 + VTQ) | Apache-2.0 (heredada) | Hugging Face; orientado a GPUs de 16 GB |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 27,85B | No disponible | NVFP4 (pesos base) | No disponible | Modelo base del que deriva este paquete |
| GGUF cuantizados convencionales del mismo modelo (Q4_K_M, Q5_K_M) | 27,85B | No disponible | GGUF | Apache-2.0 | No disponibles en los datos proporcionados |

La diferencia clave frente al modelo base NVFP4 y a los cuantizados GGUF convencionales es la receta VTQ que permite ejecutar el modelo completo en 12 GB con decodificacion especulativa, un caso de uso no cubierto por los formatos estandar.

## Limitaciones y advertencias
- No es un modelo entrenado: la calidad depende del modelo base meta-models/Muse-Glimmer-1.5-30B-NVFP4, cuya ficha y benchmarks no se aportan en la informacion disponible.
- Cuantizacion agresiva: 2,94-3,22 bpw y SQNR de 15,24-16,18 dB implican perdida potencial de calidad frente a pesos originales, especialmente en matematicas y razonamiento de precision.
- Dependencia de un ecosistema propio: los motores CUDAXceed y sus forks no son vLLM, llama.cpp ni Ollama; la ejecucion optimizada requiere el stack del autor.
- Restricciones de plataforma: la receta VTQ/NVFP4 esta calibrada para Blackwell sm_120a; en Ada Lovelace y Hopper se ejecuta mediante puentes NVFP4 a FP8/QMMA con rendimiento potencialmente distinto.
- Fechas y actividad: el repositorio tiene 2.628 descargas y 1 like, con actualizaciones muy recientes (diciembre de 2026); la madurez y estabilidad del soporte comunitario son limitadas.
- La longitud de contexto, temperatura recomendada y parametros de muestreo no se documentan en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial siempre que se mantengan avisos y atribuciones; hay que verificar las obligaciones derivadas del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win12G-NVFP4-VTQ
- Variante Win16G: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Win16G-NVFP4-VTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
