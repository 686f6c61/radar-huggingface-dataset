# 1c99/zuna-p150

## Resumen

ZUNA1.1 en Tenstorrent Blackhole p150a es un port no oficial del codificador EEG y el muestreador de 50 pasos de Zyphra/ZUNA1.1 a TTNN, el stack de software de Tenstorrent, ejecutado sobre una única tarjeta Blackhole p150a. Lo publica el usuario 1c99 como repositorio de código: no incluye pesos, grabaciones ni servidor, y los pesos de ZUNA1.1 deben obtenerse por separado del repositorio original de Zyphra.

El modelo base, ZUNA1.1 de Zyphra, es un modelo de reconstrucción e imputación de señales EEG que procesa ventanas de 64 canales por 5 segundos (2560 tokens) con un codificador de 16 capas y un muestreador iterativo de 50 pasos. Este port traslada ese pipeline a hardware Blackhole mediante TTNN, con una referencia en CPU en fp32 y comprobaciones de precisión frente a esa referencia.

Su relevancia es acotada y de carácter de investigación: el propio autor advierte de que no se reprodujo el resultado de calidad del paper y de que, con las posiciones de electrodo de plantilla, ZUNA reconstruyó canales EEG ausentes peor que una interpolación por splines esféricos (NMSE 0,46 frente a 0,42 en 8 ventanas retenidas). El repositorio está marcado como uso exclusivamente investigador y no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el port ejecuta el codificador (16 capas, con tablas RoPE) y el muestreador de 50 pasos de ZUNA1.1 en TTNN |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto de texto; la entrada fija es de 64 canales x 5 s = 2560 tokens |
| Tipos de cuantizacion | No disponible; el perfil de referencia es fp32 en CPU y el perfil `accurate` en la p150a |
| Idiomas soportados | No disponible (modelo de señales EEG, no de texto) |
| Licencia | Apache-2.0 (código y pesos según la model card de ZUNA1.1); uso investigador según Zyphra |
| Formato de pesos | No incluidos en el repositorio; los pesos se descargan aparte desde Zyphra/ZUNA1.1 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es un port de inferencia. La parte trasladada a TTNN comprende el codificador EEG de 16 capas de ZUNA1.1, incluidas las tablas RoPE y la subida de tensores a la tarjeta, y un muestreador de 50 pasos con un paso de decodificador trazado. Se acompaña de una referencia en CPU en fp32 que requiere CPU con AVX2 y torch exactamente `2.11.0+cpu`. La configuración es fija en 64 canales x 5 s (2560 tokens), batch 1 y una sola tarjeta; por ventana se pueden variar las muestras, los canales ausentes, el ruido y el layout de electrodos.

No se detallan en la información disponible los datos de entrenamiento de ZUNA1.1, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El paper asociado al primer ZUNA es C. Warner et al., arXiv:2602.18478 (2026). El port incluye su propio lector EDF y filtrado, y el autor señala que no se comparó salida a salida con el código de Zyphra ni se ejecutó el pipeline original de Zyphra, por lo que la diferencia observada frente a la interpolación por splines no se atribuye a un fallo del paper.

## Capacidades

- Reconstrucción e imputación de canales EEG ausentes en ventanas de 64 canales y 5 segundos.
- Ejecución del codificador EEG de ZUNA1.1 en TTNN sobre una Tenstorrent Blackhole p150a.
- Muestreo iterativo de 50 pasos con un paso de decodificador trazado.
- Referencia en CPU en fp32 para contraste de precisión frente a la ejecución en la tarjeta.
- Variación por ventana de muestras, canales ausentes, ruido y layout de electrodos.
- Verificación de precisión (`accurate`) frente a fp32 en CPU, con criterio fijado antes de ejecutar con los pesos reales.
- No incluye generación de texto, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Estudio de reconstrucción de canales EEG en investigación: permite ejecutar el codificador y el muestreador de ZUNA1.1 sobre Blackhole y comparar la NMSE con interpolación por splines esféricos en ventanas de 64 canales x 5 s.
- Evaluación de precisión numérica de TTNN: el perfil `accurate` y la referencia en fp32 permiten medir la distancia a fp32 en la p150a con un límite predefinido (1,5 veces la distancia de una ejecución bf16 en CPU más un margen pequeño).
- Banco de pruebas de portabilidad de modelos EEG a aceleradores: sirve para validar la traducción de capas, tablas RoPE y muestreador a TTNN antes de portar otros modelos de señales.
- Análisis de latencia en hardware: con 142,2 ms para la llamada eager al codificador y 6958,5 ms para el muestreador trazado de 50 pasos, permite caracterizar el coste por etapa en una p150a.
- Reproducción de experimentos con el dataset EEGMMIDB de PhysioNet: los scripts `reproduce.sh` fijan ventanas, canales ausentes y semilla de ruido para comparar configuraciones de layout (plantilla frente a esfera idealizada).
- Integración en pipelines de investigación con separación de pesos: al no incluir pesos, el repositorio se puede versionar y auditar como código, descargando ZUNA1.1 desde su origen bajo su propia licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos cuantitativos disponibles son métricas internas del port:

| Metrica | Resultado |
|---|---|
| NMSE de reconstrucción, 8 ventanas retenidas, 16 de 64 canales eliminados (fp32, CPU) | 0,46 ZUNA frente a 0,42 spline esférico |
| NMSE en la comprobación de la versión 0.2.0 (12 ventanas ya vistas) | 0,437 p150a frente a 0,392 spline |
| Comprobación de precisión v2 | PASS, 8 de 8 filas |
| Llamada al codificador, eager (tablas RoPE, subida, 16 capas) | 142,2 ms |
| Muestreador de 50 pasos, trazado, sin lectura de resultado | 6958,5 ms |
| Un paso del muestreador | 139,2 ms |

Las mediciones de velocidad se tomaron en un PC compartido y cargado, con tt-metal `18b718f8` (2026-12-24), batch 1, perfil `accurate` y mediana de 5 ejecuciones sobre una ventana. No se registró tiempo extremo a extremo.

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole p150a para la ejecución en TTNN, con tt-metal en el commit `18b718f8`.
- CPU con AVX2 para las referencias en CPU, con torch exactamente `2.11.0+cpu`.
- No se indica VRAM ni memoria de dispositivo necesaria; no hay datos de consumo de memoria en la información disponible.
- No se mencionan GPU (A100, H100, RTX 4090) ni ejecución en GPU consumer: el port está orientado a Blackhole y a referencia en CPU.
- Despliegue: ejecución local mediante los scripts del repositorio (`reproduce.sh`, pruebas con `pytest -m "not device"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en perfil `accurate`: 142,2 ms por llamada al codificador y 139,2 ms por paso del muestreador, con 6958,5 ms para los 50 pasos trazados. El muestreador por sí solo tarda más que los 5 segundos de EEG de la ventana. No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| 1c99/zuna-p150 | Port de inferencia EEG a TTNN | 64 canales x 5 s (2560 tokens) | Apache-2.0 (código); uso investigador según Zyphra | Código en Hugging Face y GitHub, sin pesos |
| Zyphra/ZUNA1.1 | Modelo base EEG | 64 canales x 5 s | Apache-2.0 según su model card, con restricción a uso investigador | Pesos en Hugging Face, no gated |
| Interpolación por splines esféricos (línea base) | Método clásico de imputación | Canales EEG | No aplica | Implementado en el propio port (`spline.py`, adaptado de MNE-Python) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El resultado de calidad del paper no se reprodujo: con las posiciones de electrodo de plantilla, ZUNA rellenó canales EEG ausentes peor que la interpolación por splines esféricos. El autor pide explícitamente no usar los canales reconstruidos.
- La reconstrucción fue peor que el spline en 10 de 12 ventanas con layout de plantilla (CPU y p150a) y en las 12 con el layout idealizado.
- La causa de la brecha es desconocida: el lector EDF y el filtrado son código propio del port y fp32 no se comparó salida a salida con el código de Zyphra.
- Un solo dataset (EEGMMIDB 1.0.0), un tipo de ejecución y una semilla de ruido por sujeto; las grabaciones podrían estar en los datos de entrenamiento de ZUNA1.1.
- La equivalencia entre ejecución trazada y eager se verificó bit a bit solo con perfiles anteriores.
- Los canales reconstruidos son datos imputados, no mediciones; la salida está en unidades normalizadas, no en microvoltios.
- El muestreador de 50 pasos tarda más que los 5 segundos de señal EEG de la ventana.
- Las cifras de velocidad proceden de un PC compartido y cargado, no de un host en reposo.
- Uso exclusivamente investigador; no es un dispositivo médico ni sirve para diagnóstico o tratamiento. Zyphra declara que su software y servicios son solo para investigación y no están validados para uso médico o clínico.
- Port no oficial, sin afiliación ni respaldo de Tenstorrent, Zyphra ni PhysioNet.
- El repositorio no incluye pesos ni grabaciones; los pesos se rigen por la model card y la licencia de ZUNA1.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/zuna-p150
- Modelo base: https://huggingface.co/Zyphra/ZUNA1.1
- Repositorio de código: https://github.com/1c99/zuna-p150
- Paper del primer ZUNA: https://arxiv.org/abs/2602.18478
- Dataset EEG Motor Movement/Imagery 1.0.0: https://physionet.org/content/eegmmidb/1.0.0/
- Licencia del dataset: https://physionet.org/content/eegmmidb/view-license/1.0.0/
