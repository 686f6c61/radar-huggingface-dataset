# LeoLearntoCode/ttt-e2e-nav-qwen2.5-vl-3b

## Resumen

TTT-E2E Nav · Qwen2.5-VL-3B es un checkpoint de politica de navegacion de objetos (ObjectNav) entrenado mediante clonacion de comportamiento sobre el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct. Lo publica el usuario LeoLearntoCode en Hugging Face y esta asociado al trabajo "End-to-End Test-Time Training for Object Navigation". El modelo aprende de demostraciones de PIRLNav y Habitat-Web y esta disenado para operar dentro del simulador Habitat, no como un modelo de proposito general.

Su particularidad es el entrenamiento en tiempo de test (test-time training, TTT): durante la evaluacion puede adaptar sus "fast weights" entre episodios usando correcciones dispersas de tipo DAgger. El checkpoint liberado corresponde al paso 1.800 del optimizador e incorpora MLPs TTT paralelos en las nueve ultimas capas del decodificador, ademas de una ventana de atencion deslizante de ocho turnos previos.

El modelo tiene 4.674.523.136 parametros reales segun los pesos en safetensors (por encima de los 3B nominales del nombre, al incluir el encoder visual y los modulos adicionales), un repositorio de 9,3 GB y pesos en BF16. Es relevante para investigacion en robotica y agentes encarnados que quieran reproducir o extender el paradigma de adaptacion en inferencia sobre un VLM compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) con ventana de atencion deslizante de 8 turnos y MLPs TTT paralelos en las 9 ultimas capas del decodificador |
| Parametros totales | 4.674.523.136 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion deslizante de 8 turnos previos en la politica) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), mas tokenizer e image processor |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Paso de optimizador | 1.800 |
| Clase de carga | TTTE2ENavForConditionalGeneration (Transformers 4.51.0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje con encoder visual y decodificador de lenguaje, y le anade dos elementos: una ventana de atencion deslizante limitada a los ocho turnos anteriores (adecuada para observaciones secuenciales de navegacion) y MLPs TTT paralelos en las nueve ultimas capas del decodificador. Estos MLPs constituyen los "fast weights" que se actualizan en tiempo de test.

El entrenamiento combina clonacion de comportamiento sobre demostraciones de PIRLNav y Habitat-Web. En evaluacion, la politica puede adaptarse entre episodios mediante correcciones dispersas de DAgger, lo que permite un ajuste online sin reentrenar los pesos principales. El checkpoint liberado corresponde al paso 1.800 del optimizador y se distribuye junto con tokenizer e image processor propios.

## Capacidades

- Navegacion de objetos (ObjectNav) en entornos simulados de Habitat, generando acciones a partir de observaciones visuales y el objetivo de navegacion.
- Razonamiento viso-linguistico heredado de Qwen2.5-VL-3B-Instruct para interpretar la escena y el objetivo.
- Adaptacion en tiempo de test: actualizacion de fast weights entre episodios con correcciones DAgger dispersas.
- Procesamiento de secuencias multi-turno mediante ventana de atencion deslizante de ocho turnos.
- Integracion con el ecosistema Transformers 4.51.0 a traves de la clase TTTE2ENavForConditionalGeneration.
- No se documentan capacidades de tool calling, agentes genericos, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de ObjectNav: ejecutar el script de evaluacion sobre MP3D (n224, k192) o HM3D v1/v2 para replicar los resultados del paper en simulador.
- Investigacion en test-time training: estudiar como afectan las correcciones DAgger y la adaptacion de fast weights al rendimiento entre episodios.
- Linea base para clonacion de comportamiento en robotica: comparar nuevas politicas de navegacion contra este checkpoint sobre el mismo protocolo de Habitat.
- Ablaciones de arquitectura: evaluar el efecto de la ventana deslizante de ocho turnos y de los MLPs TTT en las nueve ultimas capas.
- Desarrollo de agentes encarnados simulados: usar la politica como componente de percepcion-accion en pipelines de investigacion con Habitat.
- Estudio de eficiencia de adaptacion online: medir el coste y la ganancia de actualizar fast weights en lugar de reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el protocolo de evaluacion se dirige a episodios simulados de ObjectNav en Habitat y que sus puntuaciones deben tratarse como resultados de simulador, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos, mas memoria para activaciones, observaciones visuales y estado de la ventana deslizante; en la practica se recomienda reservar bastante mas.
- GPU recomendadas: A100 o H100 para evaluacion a escala en Habitat; una RTX 4090 (24 GB) deberia poder alojar los pesos en BF16, aunque el margen para activaciones y simulador es ajustado.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas en BF16; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente.
- Opciones de despliegue: la via soportada es la codebase TTT-E2E Nav con Transformers 4.51.0 y el simulador Habitat; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTT-E2E Nav Qwen2.5-VL-3B | 4.674.523.136 | no disponible (ventana de 8 turnos) | ObjectNav en Habitat con TTT | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-VL-3B-Instruct | ~3B nominales | no disponible en esta ficha | VLM generalista | no disponible en esta ficha | Hugging Face (oficial) |
| Politicas ObjectNav previas (p. ej. basadas en PIRLNav) | no disponible | no disponible | ObjectNav en Habitat | no disponible | no disponible |

La comparacion cuantitativa de rendimiento no esta disponible porque no se publican cifras de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; su uso previsto es la navegacion de objetos en simulador Habitat.
- Las puntuaciones, si se obtienen, son resultados de simulador y no garantizan transferencia al mundo real.
- Requiere la codebase TTT-E2E Nav y Transformers 4.51.0; la carga con clases estandar de Transformers no esta soportada.
- El entrenamiento en tiempo de test implica actualizaciones de pesos en inferencia, lo que anade complejidad y coste computacional.
- Licencia no disponible: no puede asumirse uso comercial sin verificacion previa.
- Idiomas soportados no disponibles; el modelo esta orientado a instrucciones de navegacion, no a generacion multilingue general.
- Riesgo de alucinacion y sesgos heredados de Qwen2.5-VL-3B-Instruct y de los datos de demostracion (PIRLNav, Habitat-Web), no cuantificado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: ecosistema minimo, sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/LeoLearntoCode/ttt-e2e2-nav-qwen2.5-vl-3b (URL indicada: https://huggingface.co/LeoLearntoCode/ttt-e2e2-nav-qwen2.5-vl-3b; la ID real es LeoLearntoCode/ttt-e2e2-nav-qwen2.5-vl-3b segun la informacion, registrada como LeoLearntoCode/ttt-e2e2-nav-qwen2.5-vl-3b)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper de referencia citado en la model card: "End-to-End Test-Time Training for Object Navigation" (sin URL disponible)
- Codebase TTT-E2E Nav: no disponible como enlace directo; la model card referencia scripts/eval/eval_mp3d_n224_k192.sh y ttte2enav/eval/README.md dentro del repositorio del proyecto.
