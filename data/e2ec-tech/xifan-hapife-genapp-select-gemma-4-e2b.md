# e2ec-tech/XiFan-Hapife-genapp-select-gemma-4-e2b

## Resumen

XiFan-Hapife-genapp-select-gemma-4-e2b es un ajuste fino derivado de google/gemma-4-E2B-it, publicado por e2ec-tech como componente opcional de una aplicación Android de asistencia familiar (XiFan-Hapife). El modelo no está pensado para conversación general: ha sido entrenado para una única tarea de selección de plantilla, en la que recibe una frase y devuelve un objeto JSON con cuatro campos enumerados (`template`, `period`, `category`, `cuisine`) que la app utiliza para escoger una página de solo lectura predefinida.

El ajuste se realizó mediante LoRA (rango 8, 300 pasos) con PEFT sobre el modelo base de Google, seguido de la fusión de los pesos y una exportación al formato LiteRT-LM con cuantización de rango dinámico (pesos de 4 bits en los bloques transformer). El resultado es un único fichero `.litertlm` de 3,1 GB que se ejecuta en CPU en dispositivos Android con unos 8 GB de RAM.

Su relevancia es acotada: sirve como ejemplo de despliegue on-device de un modelo Gemma 4 pequeño con una tarea estrecha y validación posterior en la app. No es un modelo de propósito general y, tras el ajuste, según el autor, solo emite el JSON objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base google/gemma-4-E2B-it; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Rango dinamico con pesos de 4 bits en los bloques transformer (export LiteRT-LM) |
| Idiomas soportados | Chino, japones e ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero unico de 3.115.614.208 bytes |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo de la familia Gemma 4 de Google. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, etc.), por lo que esos datos figuran como no disponibles. El fichero exportado conserva los codificadores de imagen y audio del modelo original, aunque la aplicación no los utiliza.

El entrenamiento consistió en un ajuste fino con LoRA (rango 8, 300 pasos) mediante PEFT sobre una única tarea: mapear una frase a un JSON con cuatro campos enumerados. Los datos de entrenamiento son exclusivamente sintéticos, generados a partir de plantillas de frases escritas para el proyecto en chino, japonés e inglés; no se usaron datos de usuario ni registros de conversaciones. Tras el ajuste, los pesos LoRA se fusionaron en el modelo y se exportó a LiteRT-LM con cuantización de rango dinámico a 4 bits en los bloques transformer. No se menciona RLHF ni DPO.

## Capacidades

- Generación de un objeto JSON con cuatro campos enumerados (`template`, `period`, `category`, `cuisine`) a partir de una frase de entrada.
- Soporte multilingüe limitado a chino, japonés e inglés, en el dominio de las frases sintéticas de entrenamiento.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No está pensado para chat ni para generación de texto libre: según el autor, tras el ajuste solo emite el JSON objetivo.
- Conserva los codificadores de imagen y audio del modelo base en el fichero, pero la aplicación no los emplea.

## Casos de uso

- Selección de plantilla en la app XiFan-Hapife: el modelo recibe una frase del usuario y devuelve el JSON que determina qué página de solo lectura mostrar; la app valida y repara la salida antes de usarla.
- Clasificación de intención en dominios acotados: con un ajuste similar, la misma arquitectura podría mapear frases a un conjunto cerrado de etiquetas para enrutar acciones en una app móvil.
- Extracción de campos estructurados en local: útil cuando se quiere evitar enviar texto del usuario a un servidor y el esquema de salida es fijo y pequeño.
- Prototipado de funciones on-device: sirve como referencia para medir latencia y consumo de memoria de un Gemma 4 E2B cuantizado en Android.
- Pruebas de validación y reparación de salidas JSON: la app que lo acompaña ilustra un patrón de validación estricta de la salida del modelo antes de consumirla.
- Evaluación de pipelines LiteRT-LM: ejemplo práctico de exportación y ejecución de un modelo ajustado con LoRA en el runtime LiteRT-LM 0.19.x.

## Benchmarks y rendimiento

| Conjunto de prueba | Entorno | Resultado |
|---|---|---|
| 90 peticiones sinteticas reservadas (sin solapamiento de fraseo con entrenamiento) | Escritorio, LiteRT-LM 0.19.2 | 84/90 correctas tal cual; 85/90 tras la reparacion de campos de la app |
| 92 elementos (conjunto anterior) | Xiaomi 11T (8 GB), LiteRT-LM 0.19.1, CPU | 84/92 correctas; mediana de ~8,5 s por peticion; primera peticion tras carga ~73 s; 50-70 s con poca memoria disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores describen únicamente esos conjuntos de prueba.

## Requisitos de hardware

- VRAM/RAM: el autor indica dispositivos Android con unos 8 GB de RAM; no se han probado dispositivos con menos de 8 GB.
- GPU recomendadas: no aplica; el runtime indicado es LiteRT-LM 0.19.x sobre CPU en Android.
- Cabe en GPU de consumo: no disponible; el formato `.litertlm` está orientado a LiteRT-LM, no a llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: LiteRT-LM 0.19.x (Android, CPU). No se documentan otras opciones.
- Latencia y throughput: mediana de ~8,5 s por petición en Xiaomi 11T; primera petición tras la carga ~73 s; 50-70 s por petición cuando hay poca memoria disponible.
- Tamaño en disco: 3,1 GB (fichero único).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| XiFan-Hapife-genapp-select-gemma-4-e2b | no disponible | no disponible | Apache 2.0 | `.litertlm`, LiteRT-LM | Ajuste LoRA para una tarea de seleccion de plantilla |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | Gemma 4 (ver pagina de licencia) | Safetensors y otros formatos del ecosistema | Modelo de proposito general; el ajuste parte de el |
| Alternativas on-device de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo está sobreajustado a una única tarea: según el autor, solo emite el JSON objetivo y no es apto para chat ni para otros usos.
- Riesgo de alucinación en los valores de los campos: la app mitiga esto validando y reparando la salida, pero el modelo por sí solo puede producir valores fuera de las enumeraciones.
- No se ha probado en dispositivos con menos de 8 GB de RAM ni en más de un modelo de teléfono.
- El fichero es grande (3,1 GB) y lento de cargar; el rendimiento se degrada notablemente con poca memoria disponible.
- Los idiomas cubiertos son chino, japonés e inglés; no hay evidencia de funcionamiento en castellano.
- Aunque la licencia del ajuste es Apache 2.0, el modelo base es de Google y está sujeto a la licencia de Gemma 4; conviene revisar ambas antes de un uso comercial.
- El fichero conserva los codificadores de imagen y audio del modelo base sin que la aplicación los use, lo que infla el tamaño.
- No se documentan sesgos específicos; los datos de entrenamiento son sintéticos y generados por plantillas, lo que limita la diversidad lingüística real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e2ec-tech/XiFan-Hapife-genapp-select-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
