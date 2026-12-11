# Lumnus/Qwen4-35B-A3B-Dflash2-INT8

## Resumen

Qwen4-35B-A3B-Dflash2-INT8 es un modelo borrador (draft model) de decodificación especulativa, cuantizado a INT8 en formato W8A8 con compressed-tensors, publicado por el usuario Lumnus. No es un modelo de lenguaje completo: es el componente que propone tokens candidatos dentro de un esquema de decodificación especulativa DFlash2, y el modelo objetivo (target) verifica cada token antes de aceptarlo. Deriva del borrador BF16 de RadixArk, Qwen4-35B-A3B-Dflash2, mediante una cuantización round-to-nearest sin entrenamiento (data-free), manteniendo la arquitectura y los codebooks BF16 intactos.

El modelo está pensado para acompañar a Qwen/Qwen4-35B-A3B y sus cuantizaciones, en particular la variante W4A8-AutoRound del mismo autor. Su utilidad práctica es reducir el tamaño del borrador un 34 % y liberar espacio de caché KV, con una mejora modesta pero medible en la tasa de aceptación y en la velocidad de decodificación de código. El autor lo recomienda para tarjetas Intel Arc Pro B70 con su kit b70-flash-next, aunque también es utilizable en otras GPU con soporte INT8 (Intel, AMD y NVIDIA Ampere en adelante) siempre que el motor soporte DFlash2.

El repositorio es pequeño (0,5 GB) y el recuento real de parámetros en safetensors es de 395.158.784, muy por debajo de los 35B que sugiere el nombre del modelo base: se trata del borrador, no del modelo objetivo. La licencia es Apache 2.0, heredada sin cambios de RadixArk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de decodificación especulativa (DFlash2), derivado de Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (según safetensors) |
| Parametros activos | no disponible (el nombre del base sugiere MoE A3B, pero no se confirma para el borrador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (compressed-tensors), solo las 46 capas lineales cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en el método DFlash2. No se ha entrenado desde cero: es una cuantización round-to-nearest, sin entrenamiento (data-free), del borrador BF16 de RadixArk. Solo se cuantizaron las 46 capas lineales y se añadió un bloque quantization_config al config.json; la arquitectura y los codebooks BF16 permanecen sin cambios. El borrador captura los estados ocultos del modelo objetivo al estilo SGLang, configuración que se conserva en el config.json.

En funcionamiento, el borrador genera propuestas de tokens que el modelo objetivo verifica; por tanto, su calidad se mide por la tasa de aceptación y por los tokens generados por paso, no por métricas de comprensión o razonamiento. El autor reporta que la versión INT8 ofrece mejoras pequeñas sobre el BF16: un 34 % menos de tamaño de fichero, más espacio para caché KV y una aceptación ligeramente superior en código.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa DFlash2; no es un modelo de propósito general.
- Aceleración de la decodificación del modelo objetivo Qwen4-35B-A3B y sus cuantizaciones.
- Mejora de la tasa de aceptación y de la velocidad de decodificación en cargas de código (5,58 tokens por paso frente a 5,55 del BF16).
- Compatibilidad con motores que soporten DFlash2 y capturen los estados ocultos del objetivo al estilo SGLang.
- Soporte de tensor paralelo del borrador alineado con el del objetivo (draft_tensor_parallel_size).
- No dispone de tool calling, agentes, visión, audio ni modo thinking propios; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en producción: se configura como borrador en vLLM con speculative-config y el objetivo verifica cada token, reduciendo la latencia de decodificación en despliegues con GPU INT8.
- Servicio de generación de código de baja latencia: el borrador muestra su mejor comportamiento en cargas de código (373,7 tok/s de decodificación frente a 360,1 del BF16), adecuado para asistentes de programación o autocompletado en IDE.
- Despliegue en Intel Arc Pro B70: junto con el kit b70-flash-next (rama b70.8-rc2) y los presets q4m*-l35d8d-8, permite montar un servidor de inferencia especulativa sobre hardware Intel.
- Aprovechamiento de memoria en GPUs con VRAM limitada: al ser un 34 % más pequeño que el borrador BF16, deja más espacio para la caché KV (2.533.834 tokens frente a 2.508.107) y permite contextos más largos o mayor concurrencia.
- Evaluación y benchmarking de pipelines especulativos: sirve para comparar tasas de aceptación y throughput entre borradores BF16 e INT8 en un mismo objetivo.
- Integración en infraestructuras multi-GPU con tensor paralelo: el parámetro draft_tensor_parallel_size permite escalar el borrador junto con el objetivo en configuraciones de varias tarjetas.

## Benchmarks y rendimiento

Datos aportados por el autor: 2 x Arc Pro B70, motor del kit l35, objetivo Lumnus/Qwen4-35B-A3B-W4A8-AutoRound, thinking desactivado, ejecuciones únicas.

| Metrica | Borrador BF16 | Este borrador INT8 |
|---|---|---|
| Cache KV, tokens | 2.508.107 | 2.533.834 (+1,0 %) |
| Codigo: tokens por paso / decodificacion | 5,55 / 360,1 tok/s | 5,58 / 373,7 tok/s (+3,8 %) |
| Prosa: tokens por paso / decodificacion | 2,14 / 135,1 tok/s | 2,05 / 133,4 tok/s (-1,3 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un modelo borrador.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,5 GB en INT8; la VRAM real en ejecución depende del motor y del tensor paralelo, pero es muy inferior a la del modelo objetivo.
- GPU recomendadas: Intel Arc Pro B70 (recomendación explícita del autor); también GPU con soporte INT8 de Intel, AMD y NVIDIA Ampere o posterior.
- Cabe en GPU de consumo: sí, por tamaño; el requisito real es que el motor soporte DFlash2 y la captura de estados ocultos del objetivo.
- Opciones de despliegue: vLLM con speculative-config (método dflash); el kit b70-flash-next para Intel Arc; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 373,7 tok/s de decodificación en código y 133,4 tok/s en prosa sobre 2 x Arc Pro B70 con el objetivo W4A8-AutoRound.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-INT8 (este) | 395 M | INT8 W8A8 | 0,5 GB | Apache 2.0 | Borrador DFlash2, +3,8 % en decodificación de código |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | BF16 | ~34 % mayor | Apache 2.0 | Borrador fuente; referencia de comparación del autor |
| Lumnus/Qwen4-35B-A3B-W4A8-AutoRound | no disponible | W4A8 AutoRound | no disponible | no disponible | Modelo objetivo usado en las pruebas |

No se dispone de información sobre otros borradores DFlash2 comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un modelo objetivo que verifique los tokens no produce salidas utilizables.
- Solo se cuantizaron las 46 capas lineales; el resto de componentes permanece en BF16, por lo que el ahorro de memoria es parcial.
- La mejora en prosa es negativa (-1,3 % en decodificación) según los datos del autor; el beneficio se concentra en código.
- Los resultados proceden de ejecuciones únicas sobre hardware concreto (2 x Arc Pro B70) y no deben extrapolarse sin validación propia.
- Requiere motores con soporte DFlash2 y captura de estados ocultos al estilo SGLang; la compatibilidad con otros motores no está garantizada.
- No se documentan idiomas soportados ni evaluación de sesgos o alucinación del borrador; estas propiedades dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no está afiliado a RadixArk, Qwen, Intel ni al proyecto vLLM; la atribución corresponde a RadixArk y al equipo de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumnus/Qwen4-35B-A3B-Dflash2-INT8
- Modelo base (borrador BF16): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado usado en las pruebas: https://huggingface.co/Lumnus/Qwen4-35B-A3B-W4A8-AutoRound
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next/tree/b70.8-rc2
