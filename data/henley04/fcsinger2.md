# Henley04/FCSinger2

## Resumen

FCSinger2 es un modelo de síntesis de voz cantada (singing voice synthesis, SVS) de autoría independiente (Henley04) publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un sistema no autorregresivo guiado por partitura (score-driven) que genera audio en una única pasada, sin difusión ni decodificación iterativa, con una tasa de trama acústica de 200 Hz y forma de onda a 24 kHz. Su innovación central es el control de timbre mediante un codificador BYOL de 1000 dimensiones especializado en canto, adaptado directamente con una proyección lineal `Linear(1000→128)`.

El modelo es relevante por su relación eficiencia-calidad: el backbone acústico MosSinger tiene 5,95 M de parámetros entrenables (26,64 M incluyendo el vocoder VAE-SiFiGAN congelado) y alcanza un RTF de 0,1314 en CPU de 16 núcleos con ONNX en FP32, lo que supone unas 4,7 veces la velocidad de DiffSinger en la misma máquina. Ofrece transferencia de timbre zero-shot a cantantes no vistos y un vocabulario de 64 símbolos IPA orientado al japonés con un subconjunto reducido de vocales inglesas.

Se publica como repositorio nuevo que no sustituye a la versión anterior FCSinger. El checkpoint principal (`mos_byol_local_latest_ema.pt`, 23,9 MB) corresponde al paso 24.000 y fue inicializado (warm-start) desde el checkpoint EMA de ERes de 192 dimensiones en el paso 77.500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer local bidireccional no autorregresivo (backbone MosSinger) + bloques de contexto a 50 Hz + pila de rendimiento a 200 Hz + combinador armónico y pila de detalle; vocoder VAE-SiFiGAN congelado |
| Parametros totales | 26.635.793 (acústicos: 5.951.219; vocoder: 20.684.574); excluye el codificador BYOL congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (ONNX RT FP32 documentado) |
| Idiomas soportados | ja, en (inventario IPA de 64 símbolos, centrado en japonés con un subconjunto de vocales inglesas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `mos_byol_local_latest_ema.pt` (formato `mos_svs_v1`, 197 tensores); exportable a ONNX RT |

## Arquitectura y entrenamiento

El backbone acústico MosSinger combina un transformer local bidireccional de 4 capas (`d_model=192`, radios `[6,8,8,10]`) con un bloque de contexto concompuerta a 50 Hz de 6 bloques (`d=256`), una pila de rendimiento a 200 Hz de 3 bloques, un combinador armónico analítico Slaney y una pila de detalle de 4 bloques, con residuos controlados por energía. La representación acústica es un log-mel de 80 dimensiones en dB con bandas mel Slaney, a 200 Hz (5 ms por trama), y la forma de onda se genera a 24 kHz con hop 120 mediante el vocoder VAE-SiFiGAN congelado. La inferencia es una única pasada paralela, determinista para una semilla fija.

El control de timbre se realiza mediante un codificador BYOL congelado a 44,1 kHz y 1000 dimensiones, seguido de una proyección directa `Linear(1000→128)`, LayerNorm y SiLU, sin puente de identidad. El entrenamiento se realiza en 24.000 pasos sobre un subconjunto local R7 de 1.837 segmentos (5,969 h), de los cuales 1.484 segmentos (4,842 h) son de entrenamiento, partiendo del checkpoint EMA aggressive de ERes de 192 dimensiones en el paso 77.500. El vocabulario consta de 64 símbolos IPA/evento (6 eventos reservados y 58 símbolos IPA). No se documenta el uso de RLHF ni DPO, ni el volumen total de tokens o horas de datos base; los datos de entrenamiento indicados son los del ajuste local.

## Capacidades

- Síntesis de voz cantada guiada por partitura en una sola pasada, sin difusión ni decodificación iterativa.
- Transferencia de timbre zero-shot: admite cualquier referencia de voz seca y selecciona automáticamente una ventana de 4 segundos mediante la CLI.
- Entrada de partitura en JSON o NPZ, con salida de forma de onda determinista para una semilla fija.
- Representación fonética IPA de 64 símbolos (6 eventos reservados y 58 símbolos IPA), centrada en japonés.
- Soporte limitado de vocales inglesas; no soporta chino.
- Inferencia exportable a ONNX Runtime en FP32, con 16 hilos y RTF de 0,1314 en CPU.
- No dispone de controles de estilo (energía, brillo, formantes, vibrato, aire, tensión) ni de modos de F0 estricto/asistido; la prosodia es siempre aprendida.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generación de voces para demos musicales: el modelo convierte una partitura JSON o NPZ con letra IPA y una referencia de voz seca en una pista cantada a 24 kHz en una sola pasada, lo que permite iterar rápidamente sobre arreglos y coros sin depender de un cantante.
- Prototipado rápido de personajes virtuales: con una referencia de 4 segundos y la proyección directa de 1000 dimensiones, se pueden generar múltiples voces (VTuber, personajes de videojuego) con la misma partitura para comparar timbres antes de contratar o entrenar un modelo dedicado.
- Renderizado por frases en producción: dado que el modelo está orientado a segmentos moderados y la calidad puede degradarse al final de utterances largas, se puede integrar en un pipeline que divida la canción en frases, renderice cada una y las concatene.
- Despliegue en entornos con pocos recursos: con 5,95 M de parámetros acústicos y un RTF de 0,1314 en CPU de 16 núcleos (11,83 s para 90 s de audio), es viable generar audio en servidores sin GPU o en estaciones de trabajo modestas.
- Aplicaciones educativas de canto: permite a un usuario escuchar su propia pieza cantada con un timbre de referencia para estudiar melodía, sílabas y prosodia antes de interpretarla.
- Generación determinista en laboratorios de investigación: la reproducibilidad exacta con semilla fija y el formato de partitura en JSON/NPZ facilitan estudios comparativos de prosodia y naturalidad entre configuraciones.
- Servicios de karaoke o accesibilidad: para usuarios con discapacidad del habla que quieran conservar su timbre en una canción grabada, siempre que la referencia sea limpia y el idioma sea japonés o inglés con el inventario limitado.

## Benchmarks y rendimiento

Se han publicado resultados de SingMOS-Pro (naturalidad automática, no MOS humano) sobre ventanas unificadas de partitura, además de resultados de similitud de identidad zero-shot.

| Sistema | Hitomania (15 ventanas) | First Love (41 ventanas) |
|---|---:|---:|
| FCSinger2 (BYOL 1000-D, paso 24.000) | 3.907 ± 0.150 | 3.412 ± 0.216 |
| FCSinger anterior | 3.806 | 2.897 |
| DiffSinger | 4.153 | 3.489 |
| NNSVS | 4.006 | 3.516 |

La figura de eficiencia-calidad documentada indica: FCSinger2, 5,95 M de parámetros acústicos, SingMOS-Pro 3.907 en 15 ventanas de Hitomania y RTF 0,1314 (11,83 s para 90 s de audio, p95 0,1660; PyTorch CPU 16 hilos RTF 0,1411); DiffSinger, 69,93 M de parámetros, RTF 0,6213, SingMOS-Pro 4.153; NNSVS, 13,28 M, RTF 0,1776, SingMOS-Pro 4.006.

En transferencia de timbre zero-shot con evaluación puramente score-a-waveform para cantantes no vistos: S_syn = 0,857 ± 0,080 y Top-1 = 10/11 (90,9 %). La versión anterior de FCSinger obtuvo S_syn = 0,866 con su propio protocolo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 23,9 MB en disco y el vocoder VAE-SiFiGAN suma 20,68 M de parámetros, por lo que la huella en memoria es pequeña y cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: no hay GPU específica documentada; la evaluación publicada se realiza en CPU de 16 núcleos (ONNX FP32 y PyTorch CPU 16 hilos).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se han publicado mediciones concretas por modelo.
- Opciones de despliegue: ONNX Runtime (FP32) y PyTorch con hilos de CPU; el repositorio de inferencia es independiente y selecciona automáticamente la ventana de referencia.
- Latencia y throughput: RTF 0,1314 en CPU de 16 núcleos con ONNX FP32 (11,83 s para 90 s de audio, p95 0,1660); RTF 0,1411 en PyTorch CPU con 16 hilos. No se publican mediciones en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros acústicos | SingMOS-Pro Hitomania | SingMOS-Pro First Love | RTF (CPU 16 núcleos) | Enfoque | Licencia |
|---|---:|---:|---:|---:|---|---|
| FCSinger2 | 5,95 M | 3.907 | 3.412 | 0,1314 | No autorregresivo, single-pass, BYOL 1000-D | Apache-2.0 |
| FCSinger anterior | No disponible | 3.806 | 2.897 | No disponible | No autorregresivo | Apache-2.0 |
| DiffSinger | 69,93 M | 4.153 | 3.489 | 0,6213 | Difusión | No disponible en la información |
| NNSVS | 13,28 M | 4.006 | 3.516 | 0,1776 | SVS estadístico | No disponible en la información |
| SoulX-Singer | 443,61 M | 4.366 | No disponible | No disponible | Diferente canción y idioma (chino), no comparable en mismo protocolo | No disponible en la información |

## Limitaciones y advertencias

- No es el modelo con mayor naturalidad absoluta: SingMOS-Pro queda por debajo de DiffSinger y NNSVS en ambas canciones evaluadas; la propuesta es una frontera de eficiencia-calidad, no la máxima calidad.
- Sin controles de estilo: no hay mandos de energía, brillo, formantes, vibrato, aire o tensión, ni modos de F0 estricto o asistido; la prosodia es siempre aprendida. Esto supone una regresión en controlabilidad respecto a FCSinger anterior.
- Datos de entrenamiento limitados: 24.000 pasos sobre 1.837 segmentos (5,969 h), con 1.484 segmentos (4,842 h) de entrenamiento; no es un reentrenamiento sobre el corpus completo, por lo que cantantes y estilos fuera de dominio pueden degradarse.
- Cobertura lingüística restringida al inventario IPA japonés más un subconjunto de vocales inglesas; no soporta chino.
- Identidad zero-shot imperfecta: Top-1 de 10/11 y S_syn de 0,857, ligeramente inferior a la del FCSinger anterior (0,866); las referencias con ruido, reverberación o procesado intenso degradan la similitud de timbre.
- Evaluación automática: SingMOS-Pro sobre dos canciones y similitud de identidad sobre tres cantantes no vistos; no se informa de pruebas formales de escucha MOS/ABX humanas.
- Degradación en cola de utterances largas: se recomienda renderizado por frases o segmentos de longitud moderada.
- Requisito de codificador de referencia: el checkpoint solo acepta embeddings BYOL de 1000 dimensiones (no ERes de 192), por lo que la inferencia necesita el TorchScript externo `model.ts` además del vocoder VAE.
- Riesgo de alucinación de contenido musical: no se documentan métricas de alucinación; el modelo solo acepta partitura y no genera letra ni estructura musical de forma autónoma.
- Sesgos y restricciones de uso comercial: no se documentan sesgos específicos; la licencia Apache-2.0 permite uso comercial, pero la procedencia y los derechos de las referencias vocales utilizadas en producción son responsabilidad del usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de reproducibilidad más allá de la evaluación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Henley04/FCSinger2
- Repositorio de código de inferencia (GitHub): https://github.com/Henley04/FCSinger2
- Espejo en ModelScope: https://www.modelscope.cn/models/syxppp/FCSinger2
