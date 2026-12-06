# Gtynnn/Plasticity-CL-Qwen3-8B

## Resumen

Plasticity-CL-Qwen3-8B es un repositorio de adaptadores LoRA publicados por el usuario Gtynnn sobre el modelo base Qwen/Qwen3-8B. No se trata de un modelo completo con pesos propios, sino de un contenedor de dos adaptadores de bajo rango entrenados mediante tecnicas de aprendizaje continuo (continual learning): un adaptador SDFT (self-distillation fine-tuning) y un adaptador RFT (rejection fine-tuning), ambos detenidos en el paso 200 de entrenamiento.

El interes del artefacto reside en su enfoque metodologico mas que en sus resultados: explora como aplicar tecnicas de plasticidad controlada sobre un transformer denso de 8.000 millones de parametros, un tamano que permite experimentacion en hardware de gama alta consumer. Los adaptadores se distribuyen en formato safetensors y ocupan en conjunto unos 3,9 GB, lo que sugiere pesos en precision de 16 bits para el rango y alpha declarados.

La informacion publicada es muy limitada: no hay model card extendida, no se declaran licencia, idiomas, pipeline ni resultados de evaluacion. Cualquier uso en produccion requeriria validacion propia y verificacion de los terminos de licencia del modelo base Qwen3-8B, del cual hereda las restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre transformer denso Qwen3-8B |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del despliegue) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (subcarpetas `sdft-step200/` y `rft-step200/`) |

## Arquitectura y entrenamiento

El artefacto contiene dos adaptadores LoRA independientes aplicados sobre Qwen/Qwen3-8B, un transformer decoder-only denso de 8.000 millones de parametros. Ambos adaptadores emplean rango 16 y alpha 32, una configuracion estandar que introduce un numero reducido de parametros entrenables en las proyecciones del modelo base. El flujo de uso indicado por el autor es cargar primero el modelo base y despues el adaptador elegido desde su subcarpeta correspondiente.

El adaptador `sdft-step200` corresponde a self-distillation fine-tuning, una variante en la que el modelo se entrena para reproducir las distribuciones de salida de una version de referencia, habitualmente con el objetivo de preservar capacidades previas mientras se adapta a un nuevo dominio. El adaptador `rft-step200` corresponde a rejection fine-tuning, una tecnica de aprendizaje por refuerzo simplificado en la que se filtran las generaciones por criterios de calidad y se reentrena sobre las muestras aceptadas. Ambos estan detenidos en el paso 200, un punto temprano que sugiere experimentacion mas que un ajuste exhaustivo. No se especifican el volumen de datos, la composicion del dataset ni si hubo etapas adicionales de alineamiento.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-8B, sujetos a la modificacion introducida por cada adaptador.
- Dos variantes de comportamiento seleccionables: SDFT (orientada a preservar el conocimiento previo durante la adaptacion) y RFT (orientada a reforzar respuestas que superan un filtro de calidad).
- Compatibilidad con el ecosistema de herramientas de Qwen3-8B en la medida en que el adaptador no degrade dichas capacidades; no verificado por el autor.
- Soporte de tool calling, agentes y modo thinking: no documentado para estos adaptadores; depende del modelo base y de la preservacion de capacidades tras el ajuste.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Experimentacion en aprendizaje continuo: comparar en un mismo modelo base el efecto de SDFT frente a RFT cargando cada adaptador por separado y midiendo la retencion de capacidades en tareas de control.
- Investigacion sobre olvido catastrofico: usar el adaptador SDFT como referencia de preservacion de conocimiento y el RFT como referencia de especializacion, evaluando la degradacion en benchmarks del modelo original.
- Evaluacion de adaptadores de bajo rango: servir de punto de partida para estudiar como afecta el rango 16 y alpha 32 a la fidelidad de la adaptacion en un modelo de 8.000 millones de parametros.
- Prototipado de pipelines de ajuste: integrar los adaptadores en flujos con PEFT y transformers para validar la carga por subcarpeta y el cambio de adaptador en caliente sobre una misma instancia del modelo base.
- Docencia y formacion tecnica: ilustrar en un taller practico la diferencia entre destilacion propia y rejection fine-tuning usando un caso reproducible y de tamano manejable.
- Base para ajustes posteriores: emplear cualquiera de los dos adaptadores como inicializacion en un entrenamiento continuado sobre un dominio concreto, dado el bajo coste de almacenamiento (3,9 GB en total).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base: Qwen3-8B en fp16 requiere aproximadamente 16 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits baja a unos 8-9 GB y en 4 bits a unos 5-6 GB.
- VRAM adicional para el adaptador: los LoRA de rango 16 anaden decenas de megabytes por adaptador, insignificante frente al modelo base.
- GPU recomendadas: A100 40 GB u H100 para fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado o para cuantizaciones de 8 y 4 bits.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, en cuantizacion de 4 bits, en tarjetas de 8-12 GB con contexto reducido.
- Despliegue: compatible con transformers + PEFT para carga de adaptadores; vLLM y TGI admiten LoRA con configuracion adicional; llama.cpp y Ollama requieren fusionar previamente el adaptador con el modelo base.
- Latencia y throughput: no disponibles; dependen enteramente del backend y del hardware empleado con el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Plasticity-CL-Qwen3-8B | LoRA sobre 8B | no disponible | no disponible | safetensors | Dos adaptadores, paso 200, sin evaluacion publicada |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | licencia Qwen (consultar) | safetensors, GGUF | Modelo base sin adaptar; referencia de capacidades originales |
| Adaptadores LoRA genericos sobre Qwen3-8B | LoRA sobre 8B | heredado | variable | safetensors | Alternativas de la comunidad sin metodologia de plasticidad declarada |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar Qwen/Qwen3-8B antes de aplicar el adaptador.
- Ausencia total de evaluacion: no hay benchmarks, curvas de perdida ni comparaciones que respalden la calidad de los adaptadores.
- Entrenamiento temprano: el paso 200 puede ser insuficiente para consolidar el comportamiento deseado; conviene validar antes de cualquier uso real.
- Licencia no declarada: la licencia del artefacto es desconocida y la del modelo base Qwen3-8B debe verificarse por separado antes de uso comercial.
- Riesgo de olvido catastrofico: el ajuste continuo puede degradar capacidades del modelo base, especialmente en el adaptador RFT; no hay datos que cuantifiquen esta perdida.
- Riesgo de alucinacion: heredado del modelo base y potencialmente amplificado por el ajuste, sin evaluacion que lo acote.
- Idiomas no documentados: no se puede asumir un rendimiento multilingue equivalente al del modelo original.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Fechas de creacion y actualizacion inusuales (noviembre y diciembre de 2026): conviene verificar la integridad y procedencia de los ficheros antes de su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gtynnn/Plasticity-CL-Qwen3-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
