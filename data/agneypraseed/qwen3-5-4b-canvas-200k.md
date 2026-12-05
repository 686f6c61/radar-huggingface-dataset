# AgneyPraseed/qwen3.5-4b-canvas-200k

## Resumen

Qwen3.5-4B Canvas 200k es un adaptador LoRA de rango 64 publicado por AgneyPraseed que convierte instrucciones en ingles sobre bodegones (still-life briefs) en codigo JavaScript ejecutable sobre un contexto Canvas 2D de 512 × 512 pixeles. No es un modelo completo: se carga sobre Qwen/Qwen3.5-4B, que aporta los pesos restantes, y se distribuye sin fusionar (unmerged), junto con su tokenizer y su plantilla de chat.

El adaptador se entrena mediante un unico epoch de supervised fine-tuning sobre 200.000 filas de entrenamiento generadas de forma procedimental por un generador de Canvas. El objetivo es acotar el comportamiento generativo del modelo base a una tarea muy concreta: emitir programas de dibujo que respeten un contrato de dibujo definido y que un renderer acotado pueda ejecutar de forma segura.

Su relevancia es acotada y experimental: es un estudio sobre generacion de codigo grafico condicionada, con resultados modestos (75 de 200 briefs individuales superados y 9 de 100 pares de composicion en ambos lados), y con una licencia de investigacion que restringe el uso comercial. Resulta util como referencia metodologica para quien trabaje en adaptadores de tarea especifica sobre modelos de 4B y en la evaluacion de codigo visual generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64) sobre transformer Qwen/Qwen3.5-4B; adaptador PEFT |
| Parametros totales | no disponible (adaptador de 0.4 GB de repo; el modelo base aporta el resto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200.000 tokens (segun el nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Distil Labs R&D (license_name: distil-labs-rd; license: other), sujeta ademas a los terminos del modelo base Qwen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, sin fusionar) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 sobre el modelo Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros aproximadamente. Se distribuye en formato PEFT con safetensors y se carga junto al modelo base, que conserva sus pesos originales; la publicacion mantiene el adaptador sin fusionar, el tokenizer y la plantilla de chat.

El entrenamiento consistio en un unico epoch de supervised fine-tuning sobre 200.000 filas de Canvas generadas de forma procedimental. Los objetivos de entrenamiento provienen del generador de Canvas, mientras que las respuestas de Kimi se usaron como referencias held-out. Adicionalmente se menciona un piloto separado supervisado por Kimi y filtrado visualmente. El estudio incluye el contrato de dibujo y un renderer acotado para los programas emitidos, lo que constituye la innovacion tecnica principal: restringir la salida a un subconjunto ejecutable y verificable de JavaScript sobre Canvas 2D.

## Capacidades

- Generacion de codigo JavaScript para un contexto Canvas 2D de 512 × 512 pixeles a partir de briefs de bodegon en ingles.
- Respeto de un contrato de dibujo definido, con salida ejecutable por un renderer acotado incluido en el estudio.
- Generacion de texto y conversacion (pipeline text-generation, tag conversational) heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: adaptador de tarea especifica para codigo grafico; no se documentan modos de razonamiento, vision ni audio.

## Casos de uso

- Prototipado de arte generativo procedural: el adaptador traduce descripciones textuales de bodegones en programas JavaScript que dibujan sobre un canvas de 512 × 512, lo que permite generar variaciones de forma automatizada dentro de un pipeline creativo.
- Evaluacion de generacion de codigo visual: sirve como banco de pruebas para medir si un modelo de 4B puede emitir codigo que respete un contrato de dibujo y se ejecute sin errores en un renderer acotado.
- Investigacion sobre adaptadores de tarea especifica: al ser un LoRA de rango 64 publicado sin fusionar, permite estudiar el efecto del fine-tuning supervisado sobre un modelo base Qwen3.5-4B con un dataset procedimental de 200.000 filas.
- Generacion de fixtures y datos sinteticos: los programas de dibujo emitidos pueden usarse como datos de prueba para validar renderers, motores de canvas o herramientas de comparacion visual.
- Educacion y demos tecnicas: ilustra de forma tangible como un adaptador pequeno restringe el comportamiento de un LLM a un dominio acotado y verificable, con metricas de exito publicadas.
- Baseline para experimentos con supervision de modelos mayores: el piloto supervisado por Kimi y filtrado visualmente (24 de 100 pares) sirve como referencia para comparar estrategias de destilacion frente al entrenamiento puramente procedimental (9 de 100 pares).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Escenas held-out renderizadas | 200 de 200 |
| Briefs individuales superados | 75 de 200 |
| Pares de composicion superados en ambos lados | 9 de 100 |
| Piloto supervisado por Kimi (pares superados) | 24 de 100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0.4 GB y el modelo base de 4B requiere el grueso de la memoria. En fp16 se situa en torno a 8-9 GB para los pesos del modelo base, cifra estimada y no confirmada por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, GPUs con 16 GB o mas permiten cargarlo en fp16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas, aunque el dato no esta documentado por el autor.
- Opciones de despliegue: PEFT sobre transformers; el repositorio incluye un archivo DEPLOYMENT.md con instrucciones, aunque su contenido no se detalla en la informacion disponible. vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Canvas 200k (este) | LoRA sobre 4B | 200.000 (segun nombre) | Codigo Canvas 2D | Distil Labs R&D (no comercial, EE. UU. y EEE) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Proposito general | Terminos Qwen | Hugging Face |
| Alternativas de generacion de codigo grafico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables en la misma categoria (adaptadores para generacion de codigo Canvas) en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de exito limitada: solo 75 de 200 briefs individuales y 9 de 100 pares de composicion se superan, lo que indica una fiabilidad baja para uso autonomo.
- Restriccion de licencia: la licencia Distil Labs R&D limita el uso a prototipado no comercial e I+D dentro de Estados Unidos y el Espacio Economico Europeo; los modelos derivados deben conservar la licencia (seccion 2.3) y la seccion 2.4 regula el entrenamiento adicional. El uso comercial requiere contactar con Distil Labs.
- Terminos adicionales: se aplican tambien las condiciones del modelo base Qwen y las del profesor Kimi, segun los avisos incluidos en el repositorio.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Dominio muy restringido: el adaptador esta especializado en bodegones sobre Canvas 2D de 512 × 512; fuera de ese contrato de dibujo su comportamiento no esta caracterizado.
- Riesgo de alucinacion: no evaluado de forma especifica; la generacion de codigo puede producir programas invalidos, de ahi la existencia de un renderer acotado en el estudio.
- Sesgos conocidos: no documentados en la informacion disponible.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto de investigacion sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AgneyPraseed/qwen3.5-4b-canvas-200k
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AgneyPraseed/painting-with-code-sft
- Informe del estudio y codigo: https://github.com/Agneypraseed/painting-with-code-sft/tree/main/study
- Instrucciones de despliegue: DEPLOYMENT.md (en el repositorio del modelo)
- Licencia Distil Labs: LICENSE (en el repositorio del modelo)
- Aviso de licencia Qwen: STUDENT_LICENSE (en el repositorio del modelo)
- Aviso de licencia Kimi: TEACHER_LICENSE (en el repositorio del modelo)
