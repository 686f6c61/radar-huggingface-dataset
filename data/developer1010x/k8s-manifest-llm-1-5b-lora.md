# Developer1010x/k8s-manifest-llm-1.5b-lora

## Resumen

k8s-manifest-llm-1.5b-lora es un adaptador LoRA desarrollado por Developer1010x sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito concreto es convertir peticiones en lenguaje natural en manifiestos de Kubernetes escritos en YAML, usando las API estables de la version 1.33. No es un modelo entrenado desde cero: el repositorio contiene unicamente los pesos del adaptador, por lo que es imprescindible cargar tambien el modelo base.

El adaptador se ha entrenado con LoRA de rango 8 en las 28 capas del transformer base, con 9.232.384 parametros entrenables, durante 600 iteraciones con tamano de lote 4 sobre 2.240 ejemplos sinteticos generados a partir de plantillas. El entrenamiento se completo en 97,5 minutos sobre un Apple M4 con 24 GB de memoria unificada, y la libreria de referencia es MLX-LM, orientada a Apple silicon.

Su relevancia radica en que demuestra una mejora medible sobre el modelo base en una tarea de dominio muy acotada: pasa del 22,9% al 56,2% de prompts que superan todas las comprobaciones de validez frente a los esquemas de Kubernetes 1.33, y del 56,2% al 87,5% en validacion estricta con kubeconform. Al mismo tiempo, la propia model card advierte de fallos sistematicos, como omitir el namespace en peticiones formuladas como "it should live in X".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre transformer decoder-only Qwen2.5-1.5B-Instruct (28 capas) |
| Parametros totales | No disponible para el adaptador; 9.232.384 parametros entrenables en el LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos); datos y codigo de entrenamiento MIT |
| Formato de pesos | Adaptador LoRA para MLX (libreria mlx); tamano del repo 0,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste se realizo con LoRA de rango 8 en las 28 capas del modelo base, lo que da lugar a 9.232.384 parametros entrenables. El entrenamiento consistio en 600 iteraciones con tamano de lote 4 sobre 2.240 ejemplos sinteticos, generados a partir de plantillas y cubriendo diez tipos de recursos de Kubernetes. La revision del modelo base utilizada fue `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion principal no es arquitectonica, sino de especializacion: el adaptador condiciona al modelo base para que responda exclusivamente con YAML valido, sin explicaciones ni bloques de codigo Markdown, separando multiples recursos con `---` y usando valores de relleno en los Secret. El entrenamiento se ejecuto en MLX-LM sobre Apple silicon (M4 de 24 GB), y la carga con `transformers` o vLLM no ha sido probada por el autor.

## Capacidades

- Generacion de manifiestos YAML de Kubernetes a partir de peticiones en ingles, usando API estables de Kubernetes v1.33.
- Cobertura de diez tipos de recursos de Kubernetes (el detalle concreto no se especifica en la informacion disponible).
- Generacion de multiples recursos en una sola respuesta, separados por una linea con `---`.
- Salida restringida a YAML sin explicaciones ni vallas de codigo, segun el prompt de sistema de entrenamiento.
- Uso de valores de relleno en Secret para evitar credenciales reales.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (razonamiento, codigo general, multilingue), aunque el adaptador esta especializado en la tarea de manifiestos y no se han evaluado esas capacidades tras el ajuste.
- No se indica soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion asistida de manifiestos en flujos de desarrollo: un desarrollador describe un Deployment, Service o ConfigMap en lenguaje natural y obtiene el YAML listo para revisar y aplicar, siempre que pase antes por `kubeconform -strict` o `kubectl apply --dry-run=server`.
- Prototipado rapido de entornos de pruebas: crear recursos basicos (Deployment con N replicas, Service, ConfigMap) en clusters de desarrollo sin escribir YAML a mano, aprovechando que el adaptador produce YAML parseable en el 100% de los casos evaluados.
- Integracion en herramientas internas de plataforma: el modelo puede actuar como paso previo a un validador automatico en un pipeline que genere borradores de manifiestos y los someta a comprobaciones de esquema antes de cualquier aplicacion.
- Educacion y documentacion: generar ejemplos de manifiestos para tutoriales o formacion interna sobre Kubernetes, con la advertencia de revisar manualmente cada salida.
- Normalizacion de peticiones en ingles: convertir descripciones informales en recursos estructurados para alimentar plantillas o generadores posteriores, aprovechando la mejora del 22,9% al 56,2% en prompts que superan todas las comprobaciones.
- Ejecucion local en Apple silicon: al estar pensado para MLX-LM, permite generar manifiestos en un portatil Mac sin GPU dedicada, util para entornos sin acceso a la nube.
- Generacion de borradores para revision humana en equipos de operaciones: el modelo acelera la escritura inicial de recursos y un ingeniero corrige namespace, valores y tipos antes de aplicar.

## Benchmarks y rendimiento

Evaluacion sobre 192 prompts reservados (168 sinteticos y 24 escritos a mano), decodificacion greedy, con comprobacion programatica frente a esquemas de Kubernetes 1.33 y los valores solicitados. Sin juez LLM.

| Metrica | Base, zero-shot | Base, 2 ejemplos | Este fine-tune |
|---|---|---|---|
| YAML parsea correctamente | 94,8% | 93,2% | 100,0% |
| `kubeconform -strict` | 56,2% | 55,7% | 87,5% |
| Todos los valores solicitados correctos | 39,6% | 45,3% | 59,9% |
| Todas las comprobaciones superadas | 22,9% | 29,7% | 56,2% |

Dato adicional de la model card: en peticiones formuladas como "it should live in X", el modelo base acerto el namespace 23 veces de 31, mientras que este adaptador lo acerto 0 veces de 31. El adaptador falla 84 de los 192 prompts de prueba.

## Requisitos de hardware

- Inferencia via MLX-LM en Apple silicon; el entrenamiento se realizo en un Apple M4 con 24 GB de memoria unificada, por lo que un equipo de esa gama es suficiente para ejecutar el adaptador junto al modelo base de 1,5B.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; para un modelo de 1,5B en precision completa se situa en el orden de unos pocos GB, y menos con cuantizacion, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el autor solo documenta ejecucion en Apple silicon con MLX-LM.
- Compatibilidad con GPU consumer (RTX 4090 y similares): no probada; la carga con `transformers` o vLLM no ha sido testeada segun la model card.
- Opciones de despliegue: MLX-LM (`mlx_lm.load` con `adapter_path`). vLLM, llama.cpp, Ollama y TGI no estan documentados ni probados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| k8s-manifest-llm-1.5b-lora (este adaptador) | 1,5B base + 9,2M LoRA | No disponible | 56,2% prompts con todas las comprobaciones superadas | Apache 2.0 (pesos), MIT (datos y codigo) | Hugging Face, 0 descargas, libreria MLX |
| Qwen2.5-1.5B-Instruct (base, zero-shot) | 1,5B | No disponible | 22,9% prompts con todas las comprobaciones superadas | Apache 2.0 | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct (base, 2 ejemplos) | 1,5B | No disponible | 29,7% prompts con todas las comprobaciones superadas | Apache 2.0 | Hugging Face, ampliamente disponible |

No se dispone de datos de otros modelos especializados en generacion de manifiestos de Kubernetes en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Omite sistematicamente el namespace cuando la peticion se formula como "it should live in X": 0 aciertos de 31 frente a 23 de 31 del modelo base. Conviene escribir "in namespace X".
- Falla 84 de los 192 prompts de prueba y puede inventar valores invalidos, como `type: Public` en un Service.
- El entrenamiento se basa en plantillas sinteticas de diez tipos de recursos, por lo que la redaccion poco habitual es su punto debil.
- Toda salida debe validarse con `kubeconform -strict` o `kubectl apply --dry-run=server` y revisarse manualmente antes de aplicarla; la model card lo advierte de forma explicita ("Do not apply its output unchecked").
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La carga con `transformers` o vLLM no ha sido probada; el uso documentado es exclusivamente con MLX-LM en Apple silicon.
- El repositorio contiene solo el adaptador; sin el modelo base Qwen2.5-1.5B-Instruct no es funcional.
- Licencia Apache 2.0 en los pesos (heredada del modelo base) y MIT en datos y codigo; se permite uso comercial, pero los pesos fueron modificados mediante LoRA.
- Riesgo de alucinacion en valores de configuracion, nombres de recursos y campos opcionales, dado el bajo porcentaje de prompts con todos los valores solicitados correctos (59,9%).
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Developer1010x/k8s-manifest-llm-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio con codigo, generador de datos y evaluacion: https://github.com/Developer1010x/k8s-manifest-llm
- MLX-LM: https://github.com/ml-explore/mlx-lm
