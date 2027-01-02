# HanzoHuang/MiniCPM5-2B-RKLLM

## Resumen

MiniCPM5-2B-RKLLM es una conversión del modelo MiniCPM5-2B de OpenBMB al formato propietario RKLLM, publicada por el usuario HanzoHuang en Hugging Face. Su objetivo es ejecutar un modelo de lenguaje de 2.000 millones de parámetros en las NPU integradas de los SoC Rockchip RK3576 y RK3588, empleando cuantización W8A8 y el runtime RKLLM 1.3.1. La conversión se realizó con RKLLM Toolkit 1.3.1 a partir de un commit concreto del modelo base de OpenBMB.

El modelo resuelve el problema de desplegar generación de texto en placas embebidas (por ejemplo, SBC de gama alta con NPU dedicada) sin depender de una GPU externa. Es relevante en el ecosistema de IA en el borde porque permite ejecutar inferencia local de un modelo de 2B con cuantización de 8 bits en pesos y activaciones, con latencias del orden de 5 a 9 segundos por petición individual en pruebas sintéticas realizadas por el autor.

La ficha describe la versión redirecta a RKLLM, no el modelo original de OpenBMB. Los datos de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la información proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base openbmb/MiniCPM5-2B; detalles no disponibles) |
| Parametros totales | 2B (según el nombre del modelo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (pesos y activaciones en 8 bits) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | .rkllm (formato propietario de Rockchip RKLLM) |

Datos adicionales: modelo base openbmb/MiniCPM5-2B; conversión con RKLLM Toolkit 1.3.1; runtime requerido RKLLM Runtime 1.3.1; tamaño del repositorio 5,7 GB; pipeline text-generation; librería rkllm.

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo base openbmb/MiniCPM5-2B, un transformer de 2.000 millones de parámetros, pero no se proporciona información detallada sobre número de capas, dimensiones ocultas, mecanismo de atención, composición del dataset de entrenamiento ni si se empleó RLHF o DPO. Lo que sí se documenta es el proceso de conversión: exportación a formato .rkllm mediante RKLLM Toolkit 1.3.1 y cuantización W8A8, lo que reduce la huella de memoria y permite ejecutar el modelo en la NPU de los SoC RK3576 y RK3588.

El autor indica que el modelo está pensado para experimentos de texto y no para control de dispositivos sin supervisión. Las pruebas de servicio se realizaron con peticiones HTTP sintéticas y herramientas separadas HassTurnOn y HassTurnOff, sin conexión a dispositivos reales. La precisión del modelo base no se cuantifica en la ficha; las latencias medidas (8,59 y 8,67 segundos en RK3576; 5,07 y 5,03 segundos en RK3588) corresponden a ejecuciones únicas y no a medias promediadas, por lo que no deben interpretarse como throughput sostenido.

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados en la model card.
- Soporte de tool calling en formato compatible con Home Assistant (herramientas HassTurnOn y HassTurnOff), con resultados mixtos: el autor reporta fallos en una petición en chino para apagar un ventilador y en un control aritmético.
- Integración con RKLLM Runtime 1.3.1 sobre NPU de Rockchip RK3576 y RK3588.
- Inferencia local sin GPU externa en placas embebidas.
- Capacidades de razonamiento y matemáticas: no documentadas en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles.
- Soporte de agentes multi-paso: no documentado; el autor advierte explícitamente que no se use para control de dispositivos sin supervisión.

## Casos de uso

- Asistente de voz doméstico en placa embebida: el modelo puede ejecutarse en la NPU de un RK3588 para interpretar comandos de luz o ventilador mediante tool calling; aunque el autor reporta fallos en chino y en aritmética, sirve como base para prototipos de automatización local sin nube.
- Prototipado de chatbots locales en inglés y chino: el tamaño de 2B y la cuantización W8A8 permiten ejecutar inferencia en SBC con RK3576, útil para demostraciones sin conexión.
- Servidor HTTP de texto en borde: el autor publica un contenedor RKLLM Docker para levantar el servidor, lo que facilita pruebas de integración mediante peticiones HTTP sintéticas.
- Evaluación de cuantización W8A8 en NPU: el repositorio permite comparar latencias entre RK3576 (8,59–8,67 s por petición) y RK3588 (5,03–5,07 s) bajo el mismo modelo y runtime.
- Investigación de despliegue edge para modelos de 2B: sirve como referencia reproducible de conversión con RKLLM Toolkit 1.3.1 y verificación de integridad mediante SHA256SUMS.
- Experimentación académica en IA en el borde: permite estudiar el comportamiento de un modelo de 2B cuantizado en memoria reducida con licencia Apache 2.0, reutilizable en trabajos de investigación sobre inferencia on-device.
- Integración con Home Assistant en modo laboratorio: las pruebas de tool calling con HassTurnOn y HassTurnOff documentan un punto de partida para validar interfaces de herramientas en local, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta latencias de ejecuciones individuales:

| Prueba | RK3576 | RK3588 |
|---|---|---|
| Petición sintética en inglés (s) | 8,59 | 5,07 |
| Petición sintética en chino (s) | 8,67 | 5,03 |
| Tool calling en chino (apagar ventilador) | fallo | fallo |
| Control aritmético | fallo | fallo |

Los datos corresponden a ejecuciones únicas y no a medias de varias repeticiones, por lo que no permiten estimar throughput sostenido ni P50/P95.

## Requisitos de hardware

- VRAM equivalente dedicada: NPU integrada de Rockchip RK3576 o RK3588; no se requiere GPU externa.
- GPU recomendadas: no aplica; el modelo está en formato .rkllm y solo se ejecuta sobre NPU de Rockchip.
- Cabida en GPU de consumo: no aplica, porque el formato .rkllm es específico de la NPU de Rockchip y no es compatible con CUDA.
- Despliegue: RKLLM Runtime 1.3.1 sobre las placas indicadas, con contenedor RKLLM Docker del autor (https://github.com/Hanzo-Huang/rkllm-docker). No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 8,59–8,67 s por petición individual en RK3576 y 5,03–5,07 s en RK3588, según las pruebas del autor.
- Throughput: no disponible; no se han publicado mediciones multiusuario ni de generación de tokens por segundo.
- Integridad de ficheros: verificar con `sha256sum -c SHA256SUMS` en el directorio RK3576/ o RK3588/ antes de cargar el modelo.
- Tamaño del repositorio: 5,7 GB (incluye ambos directorios y ficheros de verificación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-RKLLM (esta ficha) | 2B | no disponible | .rkllm / RKLLM 1.3.1 | apache-2.0 | Hugging Face (HanzoHuang) |
| openbmb/MiniCPM5-2B | 2B | no disponible | no disponible | no disponible en la ficha | Hugging Face (openbmb) |
| Alternativas en formato .rkllm para RK3576/RK3588 | no disponible | no disponible | .rkllm / RKLLM | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre el modelo base y esta conversión, ni con terceros, en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: el autor lo restringe explícitamente a experimentos de texto; no se documentan visión, audio ni otros modalididades.
- Idiomas limitados a inglés y chino; no hay información sobre calidad en otros idiomas, incluido el castellano.
- El autor reporta fallos en tool calling en chino (apagar ventilador) y en un control aritmético; no debe usarse como base fiable de razonamiento numérico.
- Riesgo de alucinación: no cuantificado en la ficha; como modelo de 2B cuantizado a 8 bits, se recomienda validación en producción.
- Uso en producción: el autor advierte que no se use para control de dispositivos sin supervisión. Las pruebas se hicieron con peticiones HTTP sintéticas y sin dispositivos reales.
- Compatibilidad: el formato .rkllm solo es ejecutable en NPU de Rockchip RK3576 y RK3588 con RKLLM Runtime 1.3.1; no es portable a GPU NVIDIA, AMD ni a runtimes locales estándar.
- Verificación de integridad obligatoria con SHA256SUMS antes de cargar; omitirla puede provocar cargas corruptas o fallos de inferencia.
- Mediaciones de latencia: las cifras son de ejecuciones únicas; no representan rendimiento sostenido bajo carga.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base puede imponer sus propios términos, no detallados en la ficha; conviene revisar openbmb/MiniCPM5-2B antes de distribución.
- Sesgos: no documentados; no hay análisis de sesgos de género, etnia ni culturales en la información disponible.
- Contexto: la longitud máxima de contexto no se especifica, por lo que no es posible planificar tareas de contexto largo sin validación empírica.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/HanzoHuang/MiniCPM5-2B-RKLLM
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Commit concreto del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/d51d4c66ed6602a87bb6db31e61f0517e04cac22
- RKLLM Docker (servidor): https://github.com/Hanzo-Huang/rkllm-docker
