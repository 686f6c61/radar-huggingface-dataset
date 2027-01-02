# na8ve/pico-sensor-4k

## Resumen

pico-sensor-4k es un modelo de series temporales en streaming desarrollado por na8ve Lab, pensado para ejecutarse en microcontroladores dentro del ámbito de TinyML. Se trata de una red minGRU (una variante de RNN con menos estados ocultos y sin necesidad de decodificación secuencial recurrente clásica) de solo 836 parámetros y 1.676 bytes de peso, que lee seis canales de telemetría de una batería por paso temporal y clasifica el estado del pack en cuatro categorías: normal, desequilibrio de celdas, envejecimiento por ESR alto y fuga térmica temprana, acompañado de una puntuación de deriva.

Su relevancia ahora radica en la combinación de tamaño extremadamente reducido, runtime en C99 sin dependencias de Python y cuantización INT8 nativa, lo que permite inferencia en dispositivos con 124 bytes de RAM en un MCU de 32 bits. Está publicado bajo licencia Apache-2.0 y forma parte del proyecto picoGRU, distribuido a través de GitHub.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minGRU, 2 capas, ancho oculto 16, entrada continua |
| Parametros totales | 836 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming paso a paso) |
| Tipos de cuantizacion | INT8 (validado en float e INT8); el runtime soporta `.mgru` con ABI v1 y CRC-16 |
| Idiomas soportados | no disponible (modelo numérico de series temporales, sin capacidad lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mgru` (1.676 bytes) + `.meta.json` |

## Arquitectura y entrenamiento

La arquitectura es minGRU, una variante de red recurrente de dos capas con ancho oculto de 16 y entrada continua, optimizada para streaming de un paso temporal cada vez. El modelo procesa seis canales de entrada (cell_v_min, cell_v_delta, pack_curr_a, cell_temp_c, dtemp_dt, esr_mohm) y produce una de cuatro clases junto a una puntuación de deriva. No emplea mecanismos de atención ni requiere el contexto completo de la secuencia, lo que explica su reducido estado interno (124 bytes de RAM en un MCU de 32 bits).

El entrenamiento se realizó sobre un registro sintético de demostración incluido en el repositorio picoGRU (`training/demos/pico-sensor-4k/`), con 320 muestras de entrenamiento y 80 de validación. Alcanzó un 100 % de acierto en esa validación, tanto en float como en INT8. No se documenta el uso de RLHF, DPO ni datos reales de packs de batería. La model card indica explícitamente que ese resultado describe datos del mismo tipo que los de entrenamiento y no dice nada sobre una batería real. El modelo se puede reentrenar con telemetría propia mediante na8ve Studio (guía módulo 04).

## Capacidades

- Clasificación de estado de pack de batería en cuatro clases: normal, cell_imbalance, high_esr_aging y thermal_runaway_early.
- Puntuación de deriva (drift score) acompañando a la clasificación.
- Procesamiento de streaming paso a paso sobre seis canales numéricos (voltaje mínimo de celda, delta de voltaje, corriente de pack, temperatura de celda, derivada de temperatura y ESR en miliohmios).
- Inferencia en microcontroladores de 32 bits con 124 bytes de RAM.
- Ejecución en runtime C99 sin dependencias de Python ni de `transformers`.
- Cuantización INT8 nativa con validación de equivalencia respecto a float.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingües, al ser un modelo numérico de clasificación de series temporales.

## Casos de uso

- Monitorización embebida de packs de batería en dispositivos portátiles: el modelo clasifica el estado a partir de lecturas de seis canales con solo 124 bytes de RAM, integrándose directamente en el firmware de un MCU de 32 bits.
- Detección temprana de fuga térmica en prototipos de laboratorio: la clase thermal_runaway_early y la puntuación de deriva permiten señalizar condiciones anómalas antes de que el pack alcance umbrales críticos, siempre acompañadas de la protección hardware existente.
- Clasificación de envejecimiento por ESR alto en bancos de pruebas: al consumir esr_mohm y cell_v_delta como entradas directas, detecta deriva de resistencia interna en ciclos de carga y descarga.
- Detección de desequilibrio de celdas en sistemas BMS de bajo coste: la entrada cell_v_delta permite identificar celdas divergentes en tiempo real sin necesidad de procesamiento en la nube.
- Base para reentrenamiento con telemetría propia: el repositorio picoGRU y na8ve Studio permiten generar un `.mgru` específico para el hardware del usuario siguiendo la guía módulo 04.
- Ejemplo didáctico de TinyML en C99: el runner `pico_run` del repositorio ejecuta un escenario de fuga térmica integrado, útil para formación en despliegue de modelos en microcontroladores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (float) | 100 % sobre 80 muestras sintéticas de demostración |
| Validacion (INT8) | 100 % sobre 80 muestras sintéticas de demostración |
| Tamaño de pesos | 1.676 bytes |
| RAM en runtime | 124 bytes (MCU de 32 bits) |

No se han publicado resultados de benchmarks sobre datos reales de batería ni comparaciones con otros modelos en la información disponible. El 100 % de validación corresponde exclusivamente a datos sintéticos del mismo tipo que los de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa 1.676 bytes de pesos y 124 bytes de RAM en runtime, por lo que no requiere GPU.
- GPU recomendadas: no aplica; el destino es un microcontrolador de 32 bits.
- Cabe en consumer GPU: sí, aunque no es su objetivo; puede ejecutarse en el host con el runtime C99 (`pico_run`).
- Opciones de despliegue: runtime C99 del repositorio picoGRU (branch v1.0.4) con el formato `.mgru` ABI v1 y CRC-16; no es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de clasificación de series temporales para TinyML en la información recibida.

## Limitaciones y advertencias

- El modelo es una plantilla para telemetría propia, no un monitor de batería: la model card advierte explícitamente de que no ha sido validado con datos reales de celdas.
- Nunca debe ser el único mecanismo de seguridad de una batería; es obligatorio mantener la protección hardware existente.
- El 100 % de validación corresponde a 80 muestras sintéticas del mismo tipo que las de entrenamiento y no es indicativo de rendimiento en producción.
- No dispone de capacidades lingüísticas ni de generación de texto; las etiquetas de idioma no están disponibles.
- Los modelos entrenados con el nivel gratuito de na8ve Studio se restringen a uso personal y de investigación no comercial (`LICENSE-SDK.txt`); el modelo publicado en Hugging Face se distribuye como Apache-2.0.
- No se han documentado sesgos, tasas de alucinación ni comportamiento fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/na8ve/pico-sensor-4k
- Repositorio picoGRU (branch v1.0.4): https://github.com/na8ve/picoGRU/tree/v1.0.4
- Repositorio picoGRU (raíz): https://github.com/na8ve/picoGRU
