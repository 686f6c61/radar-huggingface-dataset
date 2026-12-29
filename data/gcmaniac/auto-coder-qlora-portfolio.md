# gcmaniac/auto-coder-qlora-portfolio

## Resumen

auto-coder-qlora-portfolio es un adaptador LoRA (entrenado con QLoRA) publicado por el usuario gcmaniac sobre el modelo base unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit. Se trata de un export de portafolio: el repositorio contiene unicamente los pesos del adaptador y los ficheros del tokenizador (0,2 GB), no el modelo base completo, el dataset de entrenamiento ni checkpoints intermedios. El adaptador esta pensado para tareas de generacion de codigo en dominios concretos (PHP/Laravel, Python, Playwright, C/C++ y tool-calling).

El ajuste se realizo sobre 504 ejemplos sinteticos con un total de 27 pasos de entrenamiento, partiendo de una perdida inicial de 2,4562 y alcanzando 0,6749 al final (minimo 0,6553). La perdida de evaluacion paso de 2,9035 a 0,9392 sobre 7 ejemplos, y se superaron 4 de 4 comprobaciones preliminares de dominio. Estos numeros son indicativos de que el adaptador se ajusto al conjunto sintetico, pero no constituyen evidencia de mejora general en tareas de codigo no vistas.

Su relevancia es limitada y de caracter educativo: sirve como ejemplo reproducible de un flujo QLoRA con PEFT sobre un modelo de 7B cuantizado en 4 bits, y como plantilla para experimentar con adaptadores ligeros sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-7B-Instruct tiene 7,61 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el modelo base Qwen2.5-Coder-7B-Instruct soporta 131.072 tokens |
| Tipos de cuantizacion | Base cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (el modelo base Qwen2.5-Coder soporta ingles y chino principalmente, mas codigo de programacion) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit, una version cuantizada en 4 bits del transformer decoder-only Qwen2.5-Coder-7B-Instruct. El entrenamiento uso QLoRA, es decir, el modelo base permanece congelado en 4 bits y solo se actualizan las matrices de bajo rango del adaptador. El repositorio no detalla el rango, el alfa, las capas objetivo ni la tasa de aprendizaje del adaptador.

Los datos de entrenamiento consisten en 504 ejemplos sinteticos repartidos entre PHP/Laravel, Python, Playwright, C/C++ y tool-calling. El entrenamiento completo 27 de 27 pasos, con perdida de 2,4562 a 0,6749 (minimo 0,6553) y perdida de evaluacion de 2,9035 a 0,9392 sobre 7 ejemplos. No se documenta uso de RLHF, DPO ni otras tecnicas de alineacion adicionales; el dataset sintetico declara metadatos CC0-1.0 pero no se incluye en el repositorio.

## Capacidades

- Generacion de codigo en PHP/Laravel, Python, C/C++ y automatizacion con Playwright, segun los dominios del conjunto de entrenamiento.
- Soporte de tool calling / function calling, incluido como dominio de entrenamiento.
- Generacion de texto conversacional, ya que el pipeline declarado es text-generation y el modelo base es de tipo instruct.
- Razonamiento multi-paso y uso como agente: no verificado en la informacion disponible; depende en gran medida del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada; heredadas del modelo base.
- Modo de razonamiento explicito (etiquetas think): no documentado para este adaptador.

## Casos de uso

- Generacion de codigo PHP/Laravel en prototipos: el adaptador fue ajustado especificamente sobre ejemplos de este dominio, por lo que puede sugerir controladores, modelos Eloquent o rutas en entornos de desarrollo exploratorio.
- Automatizacion de pruebas con Playwright: el adaptador incluye ejemplos de este framework y puede generar scripts basicos de navegador para flujos de prueba, siempre con revision manual posterior.
- Asistentes de codigo en Python para utilidades internas: dado el sesgo del dataset hacia Python, es adecuado para generar funciones auxiliares y scripts de procesamiento en herramientas internas.
- Generacion de fragmentos de C/C++ para ejercicios o utilidades de bajo nivel: el adaptador cubre este lenguaje en su entrenamiento, por lo que puede emplearse en contextos formativos o de prototipado rapido.
- Integracion de tool calling en prototipos de agentes: al haberse entrenado con ejemplos de llamadas a funciones, puede utilizarse para experimentar con pipelines de function calling sobre el modelo base Qwen2.5-Coder.
- Banco de pruebas para investigacion sobre QLoRA: el repositorio sirve como referencia reproducible de un flujo PEFT con 27 pasos de entrenamiento y perdidas documentadas, util para comparar configuraciones de adaptadores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (2,4562 a 0,6749), perdida de evaluacion (2,9035 a 0,9392 sobre 7 ejemplos) y 4 de 4 comprobaciones de dominio superadas, que el propio autor califica como preliminares y no representativas de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base cuantizado en 4 bits de 7B requiere aproximadamente 4-6 GB de VRAM adicionales, por lo que el total se situa en torno a 5-7 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM; RTX 3060 8 GB, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (por ejemplo RTX 3060 8 GB o superior) usando el base bnb-4bit.
- Opciones de despliegue: Transformers con PEFT es la via documentada; tambien es posible fusionar el adaptador en el modelo base y servir con vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| auto-coder-qlora-portfolio (este) | Adaptador sobre 7,61B | No disponible (base 131.072) | Apache-2.0 | safetensors PEFT | 504 ejemplos sinteticos, 27 pasos |
| Qwen2.5-Coder-7B-Instruct (base sin adaptar) | 7,61B | 131.072 | Apache-2.0 | safetensors, GGUF | Modelo completo, benchmarks publicados por Qwen |
| Adaptadores LoRA de comunidad para Qwen2.5-Coder | Variable | Heredado del base | Variable (segun autor) | safetensors PEFT | Calidad dependiente del dataset; no hay comparativa directa disponible |
| Modelos de codigo de 7B (por ejemplo DeepSeek-Coder y similares) | ~7B | Variable | Variable | safetensors, GGUF | No disponibles datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- La evaluacion es muy pequena (7 ejemplos y 4 prompts de comprobacion), insuficiente para demostrar mejora general en tareas de codigo no vistas.
- El adaptador no es un modelo autonomo: requiere cargar unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit y aplicar PEFT; las condiciones de licencia y hardware del base tambien aplican.
- Riesgo de alucinacion en codigo: los 504 ejemplos sinteticos no garantizan correccion sintactica o semantica; es obligatorio probar el codigo generado antes de usarlo.
- Sesgo de dominio: el adaptador esta fuertemente orientado a PHP/Laravel, Python, Playwright y C/C++, y puede degradar o no mejorar tareas fuera de esos dominios.
- Datos de entrenamiento no incluidos en el repositorio, lo que impide auditar la composicion real del dataset (aunque el proyecto declara CC0-1.0).
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificaciones, pero el modelo base impone sus propias condiciones y atribucion.
- No se documenta soporte multilingue especifico ni longitud de contexto efectiva tras el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gcmaniac/auto-coder-qlora-portfolio
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Modelo Qwen2.5-Coder-7B-Instruct original: no incluido en la informacion proporcionada
- Paper, blog, demo o repositorio adicional: no disponible
