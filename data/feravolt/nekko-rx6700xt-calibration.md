# FeraVolt/Nekko-RX6700XT-Calibration

## Resumen

FeraVolt/Nekko-RX6700XT-Calibration es un repositorio de perfiles de calibración y configuración de inferencia para hardware AMD (RX 6700 XT) y Xeon E5-1680 v3, publicado por el usuario FeraVolt. No contiene pesos de modelo: el autor indica explícitamente que el archivo es un conjunto de ajustes propios y un perfil de enrutado de expertos (números de capa, expertos y contadores) generado a partir de 12 consultas sintéticas en ruso e inglés.

El artefacto principal, `feravolt-ru-en-r1.prof`, está pensado para acompañar a las dos partes de Swift Qwen4 35B A3B Heretic GSQ RCO IQ3_S dentro de `text/Swift-Qwen4`, y el cargador del fork `nekko-agent` verifica el SHA-256 y crea una copia de trabajo local. El README también incluye `rx6700xt.json` con parámetros y mediciones de memoria de vídeo orientadas al objetivo de 8192 MiB, excluyendo a Swift y Muse de ese límite.

Su relevancia es limitada pero concreta: documenta experimentos de rendimiento en hardware de consumo AMD para un modelo MoE cuantizado en OK_Q (IQ3_S) con ventana de 131072 tokens, con mediciones de velocidad de decodificación que oscilan entre aproximadamente 50 y 52,5 tokens/s según haya perfil o no. El propio autor reconoce que el rango se solapa y que no se ha establecido una aceleración sostenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio: contiene perfiles de calibración y ajustes de inferencia, no pesos; el modelo objetivo referenciado es Swift Qwen4 35B A3B (MoE) |
| Parametros totales | No disponible (el repositorio no aloja pesos; el objetivo citado es un 35B A3B) |
| Parametros activos | No disponible (el objetivo citado es A3B, es decir, aproximadamente 3B activos) |
| Longitud de contexto | 131072 tokens en las pruebas del modelo objetivo; el perfil en sí no define contexto |
| Tipos de cuantizacion | IQ3_S (modelo objetivo, formato GGQ/GSQ-RCO); Q8_0 en las mediciones de MTP; el repositorio no incluye cuantizaciones |
| Idiomas soportados | Ruso e inglés |
| Licencia | No disponible |
| Formato de pesos | No aplica: el repositorio es un perfil `.prof` y un JSON de configuración; el modelo objetivo se distribuye en GGUF por terceros |

## Arquitectura y entrenamiento

El repositorio no define ni entrena una arquitectura de red neuronal. `feravolt-ru-en-r1.prof` es un perfil de enrutado de expertos que almacena únicamente índices de capas, índices de expertos y contadores, calibrado con 12 consultas sintéticas en ruso e inglés. El resto de variables de inferencia se agrupan en `rx6700xt.json`, que según el autor actúa como referencia: el código del fork aplica los ajustes y el JSON por sí solo no basta para instalar en versiones anteriores.

Las pruebas se realizaron con el modelo objetivo Swift Qwen4 35B A3B Heretic GSQ RCO IQ3_S, junto con MTP (multi-token prediction), Loop T2, cuantización Q8_0 y ventana de 131072 tokens. El autor advierte que el contexto no se llenó por completo, que las respuestas difirieron entre ejecuciones y que los rangos de velocidad se solapan, por lo que no concluye que exista una aceleración sostenida del perfil.

## Capacidades

- Inferencia cuantizada en GPUs AMD con backend compatible con GGUF (rx6700xt.json y perfil asociado).
- Enrutado selectivo de expertos en modelos MoE mediante contadores e índices de capa/expert.
- Verificación de integridad SHA-256 de las copias de pesos por parte del cargador del fork.
- Medición y ajuste de presupuesto de memoria de vídeo (objetivo de 8192 MiB, con picos medidos de hasta 8149 MiB en pruebas de música de cinco minutos).
- Carga de perfiles junto a pesos divididos en dos partes (`text/Swift-Qwen4`).
- Soporte declarado para consultas en ruso e inglés.
- No se documentan capacidades de visión, audio, tool calling, agentes ni modo de razonamiento para este repositorio.

## Casos de uso

- Despliegue de Swift Qwen4 35B A3B en una RX 6700 XT: el perfil se coloca junto a los dos fragmentos de pesos y el cargador del fork valida la integridad antes de ejecutar, evitando configuraciones manuales inconsistentes.
- Reproducción de experimentos en Xeon E5-1680 v3: el JSON permite replicar las mediciones publicadas de memoria y velocidad para comparar configuraciones propias frente a las del autor.
- Presupuesto de VRAM en equipos de 8 GB: las mediciones indican que las tareas multimedia pueden ajustarse a ~8192 MiB, sirviendo como referencia al dimensionar cargas antes de lanzar trabajos pesados.
- Evaluación de overlays de enrutado MoE: `feravolt-ru-en-r1.prof` documenta el formato mínimo (capas, expertos, contadores) que puede reutilizarse como plantilla para calibrar otros perfiles bilingües ruso/inglés.
- Investigación sobre MTP en GPUs AMD de consumo: las cifras de 51,10/52,45 tok/s con perfil frente a 51,32/49,93 tok/s sin perfil permiten analizar la varianza experimental en condiciones reales.
- Automatización de pruebas de regresión de rendimiento: integrar el JSON y el `.prof` en un banco de pruebas para detectar cambios de rendimiento tras actualizar el motor o las cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se documentan mediciones de velocidad de decodificación en cuatro consultas cortas (MTP, Loop T2, Q8_0, contexto 131072):

| Condicion | Velocidad de decodificacion (tok/s) |
|---|---|
| Con perfil (`feravolt-ru-en-r1.prof`) | 51,10 y 52,45 |
| Sin perfil | 51,32 y 49,93 |

El autor señala que los rangos se solapan, que las respuestas difieren y que no se establece una aceleración sostenida. Se reporta asimismo un máximo de 8149 MiB de memoria de vídeo durante una prueba de música de cinco minutos, con el objetivo de 8192 MiB.

## Requisitos de hardware

- GPU objetivo: AMD Radeon RX 6700 XT; CPU de referencia: Intel Xeon E5-1680 v3.
- Presupuesto de VRAM de referencia: objetivo de 8192 MiB, con pico medido de 8149 MiB en la prueba de música de cinco minutos. El objetivo no aplica a Swift ni a Muse.
- Los picos pueden ser mayores cuando la preparación de texto se realiza a través de Muse, por lo que el pico total de la petición puede exceder el de la etapa multimedia.
- El autor recomienda liberar la VRAM de otras tareas pesadas antes de lanzar cargas multimedia.
- No se especifican umbrales para otras GPUs (A100, H100, RTX 4090 u otras), ni latencia, ni throughput fuera de las cifras de decodificación citadas.
- Opciones de despliegue disponibles: el que implementa el fork `nekko-agent` y su cargador; no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas que permitan una comparación técnica.

## Limitaciones y advertencias

- El repositorio no contiene pesos, diálogos ni muestras de voz; solo perfiles y parámetros, por lo que no es un modelo ejecutable por sí mismo.
- El perfil se calibró con únicamente 12 consultas sintéticas en ruso e inglés; la generalización a otras distribuciones de consultas no está comprobada.
- El contexto de 131072 tokens no se llenó en las pruebas, así que el comportamiento a ventanas completas no está validado.
- No se observa una aceleración sostenida atribuible al perfil: los rangos de velocidad con y sin perfil se solapan y las respuestas difieren.
- Las mediciones de VRAM no garantizan la ausencia de errores de asignación de memoria en otros tipos de petición.
- La licencia no está declarada, lo que impide conocer de forma explícita las condiciones de uso comercial.
- El uso del perfil depende del código del fork `nekko-agent`; en versiones anteriores el JSON por sí solo no aplica los ajustes.
- El repositorio registra 0 descargas y 0 likes, sin evidencia externa de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FeraVolt/Nekko-RX6700XT-Calibration
- Cargador del fork (launch.py): https://github.com/feravolt/nekko-agent/blob/main/apps/desktop/atomic/launch.py
- Documentación de ajustes multimedia (aio-gpt.md): https://github.com/feravolt/nekko-agent/blob/main/docs/aio-gpt.md
