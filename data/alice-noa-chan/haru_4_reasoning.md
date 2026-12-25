# alice-noa-chan/haru_4_reasoning

## Resumen

Haru v4 Reasoning es un modulo experimental y opcional publicado por alice-noa-chan que refina el estado oculto de un decodificador de historias en coreano. No es un modelo autonomo: requiere cargar uno de los modelos base emparejados (Haru v4, Haru v4 Large o Haru v4 Student) y anade entre 241.985 y 959.105 parametros extra segun la variante.

El modulo aplica pases adicionales de refinamiento sobre el estado oculto mediante un bloque de decodificador reutilizado y un pequeno revisor causal, con una puerta aprendida que controla la actualizacion. El numero de pases extra es configurable (0, 1, 2, 4 u 8, segun el nivel de esfuerzo), pero el propio autor documenta que incrementar los pases no aumenta el numero de respuestas correctas en las pruebas realizadas.

Su relevancia es limitada pero informativa: se publica como evidencia negativa sobre si un mecanismo ligero de revision causal mejora el razonamiento en generacion de historias. En la muestra fija de 64 pasajes y 48 pares de preguntas, Haru v4 Large respondio correctamente ambos enunciados en 2 de 48 pares en todos los niveles de esfuerzo, mientras que las dos variantes menores obtuvieron 0 de 48. El modelo se distribuye bajo licencia MIT y el dataset de origen (Tiny-Ko-Stories) mantiene CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de refinamiento de estado oculto sobre decodificador transformer; reutiliza un bloque del decodificador base y un revisor causal pequeno con puerta aprendida |
| Parametros totales | No aplica de forma aislada; parametros extra del modulo: 241.985 (haru_4 y haru_4_student) y 959.105 (haru_4_large) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del decodificador base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT (pesos y codigo incluido); dataset de origen CC BY 4.0 |
| Formato de pesos | safetensors (descargados y verificados por checksum por el CLI) |

## Arquitectura y entrenamiento

Cada pase de refinamiento reutiliza un bloque del decodificador base y un revisor causal pequeno, y una puerta aprendida decide cuanto se actualiza el estado oculto. El modulo no produce una transcripcion visible de razonamiento. Se ofrecen cinco niveles de esfuerzo (none, low, medium, high, xhigh) que corresponden a 0, 1, 2, 4 y 8 pases extra; el valor por defecto es ninguno (0 pases).

Cada revisor se entreno durante 120 actualizaciones sobre 480 ventanas de entrenamiento reproducidas, con los pesos del modelo base congelados. Los tres modulos usaron un split filtrado derivado de Tiny-Ko-Stories. Los parametros del modulo se emparejan con un modelo base concreto segun la tabla del autor: haru_4 con Haru v4, haru_4_large con Haru v4 Large y haru_4_student con Haru v4 Student. El archivo bindings.json lista los digests del modelo, tokenizador y revisor, y no se requieren checkpoints en formato pickle ni estados de optimizador.

## Capacidades

- Refinamiento del estado oculto de un decodificador de historias en coreano mediante pases adicionales opcionales.
- Control del numero de pases mediante niveles de esfuerzo (none, low, medium, high, xhigh).
- Integracion con el CLI de Haru en Python 3.11 o superior, con descarga y verificacion de checksums de safetensors y tokenizador.
- Generacion de historias solo en combinacion con el modelo base emparejado; no genera texto de forma autonoma.
- No produce transcripcion visible de razonamiento (no hay salida de etiquetas think).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del coreano.

## Casos de uso

- Estudio de mecanismos de revision causal: el modulo permite medir si pases adicionales de refinamiento sobre el estado oculto cambian la calidad de las respuestas, en un entorno reproducible con 64 pasajes y 48 pares de preguntas fijos.
- Investigacion de evidencia negativa en razonamiento: sirve como referencia documentada de que aumentar los pases (de 1 a 8) no incrementa el numero de pares resueltos correctamente.
- Generacion de historias en coreano con control de esfuerzo: se puede ejecutar el CLI con el modelo base y comparar configuraciones none frente a high o xhigh para evaluar el efecto en el texto generado.
- Sanity check de infraestructura de despliegue: los ficheros safetensors con digests verificados en bindings.json facilitan validar pipelines de descarga y verificacion de checksums en un entorno limpio.
- Pipeline de investigacion de bajo coste: al anadir solo entre 241.985 y 959.105 parametros a un modelo congelado, el entrenamiento y la evaluacion de nuevas variantes del revisor son economicos frente a reentrenar el decodificador.
- Reproduccion academica de ablaciones: permite reproducir la comparativa publicada en docs/prompt_comparison.md con Python 3.11+ y el checkout de la rama v4.0.0 del repositorio.
- Evaluacion de riesgos en contenido infantil: dado que el autor advierte de contradicciones con el prompt y contenido inapropiado, el modulo puede usarse para construir filtros de revision antes de compartir historias con ninos.

## Benchmarks y rendimiento

| Metrica | haru_4 | haru_4_student | haru_4_large |
|---|---|---|---|
| Pares de preguntas respondidos correctamente (mejor version), sobre 48 | 0 | 0 | 2 |
| Pares correctos en todos los niveles de esfuerzo | 0 | 0 | 2 |

Datos procedentes de la comparativa del autor con una muestra fija de 64 pasajes de historia y 48 pares de preguntas. Mas pases cambiaron algunas salidas pero no aumentaron el numero de pares correctos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No se dispone de cifras de VRAM especificas: el modulo anade solo 241.985 parametros (haru_4 y haru_4_student) o 959.105 (haru_4_large), pero el requisito dominante depende del decodificador base emparejado.
- El tamano del repositorio en Hugging Face se lista como 0,0 GB, coherente con un modulo muy pequeno; los pesos base se descargan por separado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- No se confirma compatibilidad con GPU de consumo; depende del modelo base.
- Despliegue: el autor proporciona un CLI propio (python -m haru.hub_inference) que descarga safetensors y tokenizador y verifica checksums. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste adicional por pase se limita a la ejecucion del bloque reutilizado y el revisor causal.

## Comparativa con modelos similares

| Modelo | Parametros extra | Modelo base | Licencia | Pares correctos |
|---|---|---|---|---|
| haru_4 | 241.985 | Haru v4 | MIT | 0 de 48 |
| haru_4_student | 241.985 | Haru v4 Student | MIT | 0 de 48 |
| haru_4_large | 959.105 | Haru v4 Large | MIT | 2 de 48 |

No se han encontrado en la informacion disponible modelos comparables de otros autores en la misma categoria (modulos de refinamiento de estado oculto para decodificadores de historias en coreano): no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar frases por si solo y requiere el modelo base emparejado correcto.
- El valor por defecto esta desactivado (nivel none); el autor recomienda empezar con la revision deshabilitada.
- Aumentar el numero de pases no incrementa el numero de respuestas correctas en la medicion publicada; los dos modelos pequenos puntuan 0 de 48.
- El modulo no genera una transcripcion visible de razonamiento, por lo que no ofrece trazabilidad interpretable de los pases aplicados.
- El modelo puede contradecir el prompt o generar material inapropiado; el autor recomienda revisar las historias antes de compartirlas con ninos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Solo coreano (ko); no se documenta soporte multilingue.
- Riesgo de alucinacion en generacion de historias: no cuantificado en la informacion disponible.
- Licencia MIT para pesos y codigo, con uso comercial permitido por la licencia; el dataset de origen Tiny-Ko-Stories tiene CC BY 4.0, que exige atribucion. El repositorio no distribuye ejemplos de entrenamiento.
- No hay checkpoints en pickle ni estados de optimizador; el despliegue depende de las versiones compatibles del CLI y de la rama v4.0.0 del repositorio GitHub.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Modelo base Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Modelo base Haru v4 Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Modelo base Haru v4 Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Coleccion Haru: https://huggingface.co/collections/alice-noa-chan/haru-6abb683d0a8b9677162d7704
- Repositorio GitHub: https://github.com/alice-noa-chan/haru
- Comparativa de prompts (documentacion): https://github.com/alice-noa-chan/haru/blob/main/docs/prompt_comparison.md
- Dataset Tiny-Ko-Stories: https://huggingface.co/datasets/psymon/Tiny-Ko-Stories
