# DevHunterAI/RubiCoder-v4-2M

## Resumen

RubiCoder-v4-2M es un modelo hibrido de generacion de codigo desarrollado por DevHunterAI, publicado en Hugging Face bajo licencia MIT. Se trata de la cuarta iteracion de la serie RubiCoder y combina dos componentes neurales con una capa simbolica: un decodificador causal a nivel de byte (`TinyDecoder`, 2.223.330 parametros) orientado a continuacion libre de codigo Python, y un nucleo neuronal (`TinyCoreV3`, 244.494 parametros) que actua como enrutador de intenciones, seleccion de plantillas y gestion de dialogo. En total, el repositorio contiene 2.419.938 parametros reales segun los pesos en safetensors.

El modelo aborda un problema concreto: la generacion de fragmentos de codigo Python cuando la seleccion por plantillas predefinidas no cubre la peticion del usuario. Frente a v3, que era puramente un sistema de enrutamiento y plantillas, v4 incorpora un decodificador generativo real entrenado sobre unos 70 millones de tokens de codigo Python extraidos de la biblioteca estandar de CPython y de sympy. La salida del decodificador se trata como una propuesta que debe superar una validacion con `compile()`; si no compila, el pipeline recurre a la seleccion por plantillas.

Por su tamano (2,4M de parametros totales) y su contexto de 256 tokens, es un modelo de proposito muy acotado, pensado para entornos con recursos minimos (el autor lo entreno en una RTX 4050) y para tareas de generacion de fragmentos cortos de Python. No es un modelo de proposito general ni compite con LLM de gran escala; su interes reside en la combinacion de un decodificador neuronal minimo con una capa simbolica de validacion y en la honestidad de sus metricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: decodificador transformer causal a nivel de byte + nucleo neuronal de enrutamiento + capa simbolica (AST, reglas, validacion `compile()`) |
| Parametros totales | 2.419.938 (2.223.330 del decodificador + 244.494 del nucleo + 0 de la capa simbolica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana del decodificador; ventanas de entrenamiento de 257 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Detalles adicionales del decodificador: vocabulario de 258 simbolos (ids 0-255 para bytes, mas BOS y PAD), embedding de 288 dimensiones, embeddings posicionales aprendidos, 3 bloques causales con LayerNorm, atencion multi-cabeza de 6 cabezas con mascara, FFN de 288 a 576 a 288, y cabeza de salida de 288 a 258.

## Arquitectura y entrenamiento

El componente generativo es un transformer causal a nivel de byte con 3 bloques, 6 cabezas de atencion y dimension oculta de 288, que opera sobre un vocabulario de 258 simbolos (bytes mas tokens especiales BOS y PAD) con embeddings posicionales aprendidos y una ventana de contexto de 256 tokens. El segundo componente, `TinyCoreV3`, es un nucleo neuronal de 244.494 parametros sin cambios respecto a la version 3, que implementa cabezas de intencion, enrutamiento, seleccion de generacion y dialogo. La capa simbolica no tiene parametros y aplica analisis AST, reglas y validacion mediante `compile()` como red de seguridad.

El entrenamiento del decodificador utilizo dos corpus de codigo Python: la biblioteca estandar de CPython (`Lib/`, 2.085 archivos, 41,7 MB) y sympy (28,3 MB), sumando 70,2 millones de tokens a nivel de byte. Segun el autor, esta cifra esta alineada con Chinchilla (aproximadamente 20 tokens por parametro; 2,2M x 20 = 44M, por lo que 70,2M supera el minimo). El entrenamiento se realizo en ventanas de 257 tokens (273.000 ventanas), durante 8 epocas, en bf16 sobre una RTX 4050, con una perdida de validacion final de 0,773, lo que corresponde a una perplejidad a nivel de byte de 2,2. No se menciona uso de RLHF ni DPO. La innovacion principal es el diseno hibrido: la salida del decodificador se considera una propuesta que debe pasar la validacion `compile()`; en caso contrario, el pipeline recurre a la seleccion por plantillas del nucleo v3.

## Capacidades

- Generacion de codigo Python en forma libre a nivel de byte, orientada a fragmentos cortos (continuacion de snippets).
- Enrutamiento de intenciones y seleccion de plantillas mediante el nucleo `TinyCoreV3` (245 tareas cubiertas por la ruta de plantillas).
- Gestion de dialogo multi-turno basica (el ejemplo de uso incluye una peticion de seguimiento como "bunu async yap").
- Validacion sintactica de la salida mediante `compile()` y capa simbolica con AST y reglas.
- Soporte de dos idiomas: turco e ingles.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del enrutamiento y la seleccion de plantillas.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de snippets Python en entornos con recursos minimos: el decodificador de 2,2M de parametros puede ejecutarse en CPU o en GPU de gama baja para producir borradores de funciones cortas, utiles en herramientas de autocompletado ligero o en entornos embebidos.
- Prototipado rapido de utilidades de script: para peticiones como ordenar una lista de usuarios por puntuacion o leer un fichero JSON, el pipeline combina la ruta de plantillas (mas fiable) con la generacion libre cuando no hay plantilla, y valida el resultado con `compile()` antes de devolverlo.
- Asistente de codigo en turco e ingles: el soporte de ambos idiomas permite integrarlo en interfaces de chat donde el usuario formula peticiones en turco y espera codigo Python, con el nucleo de dialogo gestionando el seguimiento de la conversacion.
- Filtro o generador de borradores en pipelines de CI: dado que la salida se valida con `compile()`, puede usarse como generador de propuestas que un paso posterior verifica, descartando las que no compilan (el autor reporta una tasa de compilacion de 5/8 en su banco fijo).
- Educacion y demostraciones: su tamano reducido y su entrenamiento reproducible (script `train4.py`, aproximadamente una hora en una GPU de portatil) lo hacen adecuado para ensenar conceptos de transformers a nivel de byte, enrutamiento hibrido y validacion simbolica.
- Generacion de codigo con estilos de la biblioteca estandar y sympy: el modelo reproduce idiomas como `.diff()`, `assertEqual` o `Matrix`, por lo que puede emplearse para generar ejemplos de test o fragmentos con ese estilo, siempre tratando la salida como borrador.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado en la model card es un banco fijo de 8 prompts con validacion de compilacion:

| Metrica | Epoca 1 | Final |
|---|---|---|
| Tasa de compilacion (8 prompts) | 1/8 | 5/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 para los 2,4M de parametros totales; cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: el autor entreno en una RTX 4050; para inferencia basta con cualquier GPU consumer moderna (serie RTX 30/40, GTX 16xx) o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas; tambien en entornos sin GPU.
- Opciones de despliegue: el autor proporciona la libreria `pme4` (clase `PME4` y `TinyDecoder.from_pretrained`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y el codigo especifico de `pme4` condicionan el despliegue.
- Latencia y throughput: no disponibles. El entrenamiento se estima en aproximadamente una hora en una GPU de portatil.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. A continuacion se compara en atributos estructurales con alternativas de la misma categoria (modelos minimos de generacion de codigo), indicando los datos no disponibles:

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| RubiCoder-v4-2M | 2,4M | 256 tokens | MIT | tr, en | Hibrido decodificador + enrutador + capa simbolica |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada modelos comparables con datos verificables |

## Limitaciones y advertencias

- Contexto muy corto: 256 tokens, suficiente solo para fragmentos breves; no admite conversaciones largas ni archivos completos.
- Semantica superficial: el autor indica que el codigo generado compila aproximadamente el 60% de las veces y rara vez es optimo; debe tratarse siempre como borrador.
- Fuga de idiomas de la biblioteca estandar y sympy: aparecen construcciones como `.diff()`, `assertEqual` o `Matrix` aunque no sean apropiadas para el contexto.
- Tasa de compilacion limitada: 5/8 en el banco fijo de 8 prompts; el pipeline depende de la validacion `compile()` y del fallback a plantillas para ser fiable.
- Cobertura de tareas acotada: la ruta de plantillas cubre 245 tareas; fuera de ellas, la calidad depende del decodificador.
- Idiomas limitados a turco e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion: al ser un modelo generativo minimo, puede producir APIs o funciones inexistentes; la validacion sintactica no garantiza correccion semantica.
- Licencia MIT: permite uso comercial, pero no se documentan garantias ni soporte; el autor describe el modelo como un techo esperado de aproximadamente 2M de parametros.
- No se documentan sesgos especificos; el entrenamiento se limita a codigo Python de CPython y sympy, lo que sesga el estilo hacia esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/RubiCoder-v4-2M
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
