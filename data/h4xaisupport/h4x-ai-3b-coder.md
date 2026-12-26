# h4xaisupport/h4x-ai-3B-coder

## Resumen
h4x-ai-3B-coder es un adaptador LoRA publicado en Hugging Face por el usuario h4xaisupport, entrenado mediante SFT sobre el modelo cuantizado en 4 bits unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit. No es un modelo completo, sino un delta de pesos LoRA que debe aplicarse sobre ese modelo base de 3.000 millones de parametros para producir inferencia. El problema que aborda es el ajuste fino de un modelo de codigo de tamano reducido con recursos limitados, aprovechando la cuantizacion de 4 bits y el flujo de trabajo de Unsloth y TRL.

El artefacto se creo y actualizo el 26 de diciembre de 2026, cuenta con 0 descargas y 0 me gusta, y no publica informacion sobre el dataset de entrenamiento, hiperparametros, licencia ni idiomas. Su relevancia es, por tanto, muy limitada fuera del entorno del propio autor: sirve como ejemplo de pipeline de ajuste con PEFT y TRL, pero no como alternativa contrastada a modelos de codigo de su categoria. Cualquier evaluacion en produccion debera partir de la del modelo base Qwen2.5-Coder-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-Coder-3B-Instruct en cuantizacion de 4 bits (BNB) |
| Parametros totales | No disponible para el adaptador; modelo base: 3.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | 4 bits (el modelo base se distribuye en bnb-4bit); el adaptador se publica en precision de PEFT |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | Pesos PEFT LoRA; el modelo base en safetensors en el repositorio de unsloth |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-Coder-3B-Instruct, un transformer autoregresivo decodificador de 3.000 millones de parametros, ajustado para instrucciones y tareas de codigo. El entrenamiento de este adaptador se realizo con SFT (supervised fine-tuning) mediante TRL, con PEFT 0.22.0, Transformer 5.18.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, dentro del flujo habitual de Unsloth. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, rango del LoRA, epochs ni regimen de aprendizaje; tampoco se indica si hubo RLHF o DPO posteriores.

La innovacion tecnica del enfoque no esta en la arquitectura, sino en el procedimiento: entrenar un adaptador compacto sobre un modelo base cuantizado a 4 bits, lo que reduce los requisitos de memoria frente a un ajuste completo. El resultado es un delta de pesos separable que debe cargarse junto con el modelo base. El identificador "h4x-lora-v5" sugiere una quinta iteracion del adaptador, pero no se publican registros de versiones anteriores ni comparativas entre ellas.

## Capacidades
- Generacion de texto y de codigo en el marco de un modelo de codigo instructivo, heredadas del base Qwen2.5-Coder-3B-Instruct; el ajuste SFT puede orientar el estilo o el dominio, pero no hay documentacion que lo acredite.
- Razonamiento sobre codigo y completado de instrucciones de programacion.
- Capacidad multilingue: no disponible (no se especifican idiomas).
- Tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Coder soporta function calling, pero no hay confirmacion de que el adaptador lo conserve.
- Modo think: no disponible.
- Vision y audio: no disponibles.
- Agentes y razonamiento multi-paso: no documentado.
- Ejecucion autonoma de tareas largas: no documentado; el contexto efectivo dependera del modelo base y de como se aplique el adaptador.

## Casos de uso
- Prototipado de ajuste fino con PEFT y TRL: el adaptador sirve como referencia para reproducir un pipeline de SFT sobre un modelo cuantizado en 4 bits con Unsloth, por ejemplo para equipos que preparan su propio LoRA y quieren comprobar la carga del adaptador con `PeftModel`.
- Autocompletado de codigo en entornos de baja memoria: al apoyarse en Qwen2.5-Coder-3B-Instruct cuantizado, puede desplegarse en GPU de consumo; ahora bien, el rendimiento real del adaptador no ha sido evaluado y debe medirse frente al modelo base antes de usarlo.
- Experimentos academicos reproducibles: sirve para estudiar el efecto de cuantizar un modelo base antes de entrenar un LoRA (QLoRA) y comparar la fidelidad del adaptador frente a un entrenamiento en 16 bits.
- Integracion en pipelines locales de completado o revision asistida de codigo: siempre que se prefiera un modelo pequeno en 4 bits y se acepte la ausencia de garantias documentadas; el contexto teorico esta acotado por el modelo base (32.768 tokens).
- Generacion de tests unitarios o comentarios de codigo en prototipos: el uso tipico del base instructivo de codigo; debe validarse que el adaptador no degrade estas capacidades.
- Base para ajustes incrementales posteriores: el adaptador puede servir como punto de partida para nuevos experimentos con TRL y Unsloth, dado que el repositorio expone las versiones exactas de las dependencias usadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador LoRA pesa muy poco por si mismo (tipicamente decenas de megabytes para un rango moderado), pero requiere cargar el modelo base Qwen2.5-Coder-3B-Instruct.
- Inferencia en 4 bits sobre el modelo base: aproximadamente 2 a 3 GB de VRAM para los pesos, mas memoria de contexto y activaciones; en configuraciones de contexto largo (hasta 32.768 tokens) la activacion puede elevar la huella por encima de 4-6 GB.
- GPU aptas: caben en tarjetas de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090; tambien en A10, L4, A100 o H100, aunque estas ultimas desaprovecharian un modelo de 3B.
- Cabe en GPU de consumo con cuantizacion de 4 bits, siempre que la tarjeta tenga al menos 6-8 GB de VRAM y se use el modelo base cuantizado que acompania al adaptador.
- Opciones de despliegue: transformers con PEFT (el metodo documentado en la model card), TRL para ajuste, y, tras fusionar el adaptador con el base, vLLM, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| h4x-ai-3B-coder (este) | 3B (base) + LoRA | No disponible (base: 32.768) | No disponible | PEFT LoRA sobre base bnb-4bit | Sin evaluacion publicada; 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF, bnb-4bit | Modelo de referencia con documentacion y benchmarks |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF | Mejor calidad de generacion de codigo a mayor coste de VRAM |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Llama 2 Community License | Safetensors, GGUF | Alternativa de codigo con licencia restrictiva para uso comercial |

## Limitaciones y advertencias
- La model card no documenta datos de entrenamiento, licencia ni idiomas; la licencia es un campo vacio ("license"), por lo que los derechos de uso comercial no pueden determinarse con seguridad.
- Al ser un adaptador LoRA debe cargarse con PEFT sobre el modelo base exacto; usar otro base o fusionar con un cuantizado distinto puede producir errores o degradar la calidad.
- No hay resultados de benchmarks del adaptador ni comparaciones con su modelo base, por lo que no se puede verificar que el SFT mejore el rendimiento en tareas de codigo; existe riesgo de sobreajuste y de olvido catastrofico de capacidades del base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 3B, especialmente en generacion de codigo, APIs y dependencias; no se han publicado mitigaciones.
- El contexto maximo dependera de como se aplique el adaptador sobre el modelo base cuantizado y no se ha documentado su comportamiento en ventanas largas.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre filtrado de contenido de seguridad.
- El repositorio presenta 0 descargas y 0 me gusta y una antiguedad de minutos en el momento de la consulta; no existe validacion de la comunidad.
- El ajuste sobre un modelo base cuantizado en 4 bits (QLoRA) puede introducir pequenas perdidas frente a entrenar sobre el modelo en 16 bits; no se han publicado mediciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/h4xaisupport/h4x-ai-3B-coder
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Modelo Qwen2.5-Coder-3B-Instruct original (mencionado como base de la cadena): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
