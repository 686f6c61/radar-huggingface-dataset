# doji-tech/tiny-marigold-depth-pipe

## Resumen

Tiny random Marigold depth pipeline es un repositorio de pesos aleatorios publicado por doji-tech bajo el identificador `doji-tech/tiny-marigold-depth-pipe`. No es un modelo entrenado ni un checkpoint utilizable para inferencia real: la propia model card lo describe como "random weights, for tests only" y advierte de que sus salidas son ruido. Se trata, por tanto, de un artefacto de pruebas y no de un modelo de profundidad monocular funcional.

El repositorio empaqueta los componentes dummy del test oficial de la libreria diffusers 0.43.0 (`tests/pipelines/marigold/test_marigold_depth.py`), generados con `get_dummy_components` y semilla `torch.manual_seed(0)`, y guardados con `save_pretrained`. El pipeline asociado es `MarigoldDepthPipeline`, orientado a la estimacion de profundidad monocular mediante difusion, pero en esta version los pesos no contienen conocimiento aprendido.

Su relevancia es exclusivamente de ingenieria: sirve para ejecutar pruebas de regresion rapidas del proyecto tools.doji.diffusers sin descargar los checkpoints reales de Marigold, que son mucho mas pesados. Con 1.428.164 parametros y un tamano de repositorio practicamente nulo, esta pensado para CI y validacion de integraciones, no para produccion ni para evaluacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pipeline de difusion para profundidad monocular (MarigoldDepthPipeline, diffusers) |
| Parametros totales | 1.428.164 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio contiene los componentes dummy del pipeline `MarigoldDepthPipeline` de diffusers 0.43.0, es decir, la estructura de un modelo de difusion para estimacion de profundidad monocular con pesos inicializados aleatoriamente (semilla 0). No ha habido entrenamiento: no existen datos de entrenamiento, tokens procesados, ni fases de RLHF o DPO. Los tensores son los que produce `get_dummy_components` en los tests oficiales de diffusers y se serializan con `save_pretrained`.

La generacion del artefacto esta documentada en el repositorio tools.doji.diffusers, concretamente en el script `tools/tiny_pipelines/make_tiny_safetensors.py`, y su proposito es servir a las pruebas de regresion de esa herramienta. Cualquier innovacion tecnica del Marigold original (difusion latente aplicada a depth, ensemble de predicciones, etc.) no aplica aqui, porque los pesos no codifican ninguna funcion aprendida.

## Capacidades

- No genera predicciones de profundidad utiles: la model card indica explicitamente que las salidas son ruido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- Su unica funcion es actuar como fixture de test para validar la carga del pipeline `MarigoldDepthPipeline` y el flujo de `save_pretrained`/`from_pretrained`.

## Casos de uso

- Pruebas de regresion en CI: cargar el pipeline con `MarigoldDepthPipeline.from_pretrained("doji-tech/tiny-marigold-depth-pipe")` para verificar que la integracion de tools.doji.diffusers no se rompe con nuevas versiones de diffusers, sin coste de descarga ni de computo.
- Validacion de serializacion: comprobar que `save_pretrained` y la recarga de componentes (UNet, scheduler, etc.) producen tensores con las formas esperadas.
- Tests unitarios de preprocesado y postprocesado: ejecutar el pipeline sobre imagenes sinteticas para validar formas de entrada y salida, normalizacion y tipos de dato, ignorando la calidad del resultado.
- Desarrollo de herramientas de visualizacion de mapas de profundidad: usar las salidas de ruido como entrada controlada para depurar renderizado y paletas de color.
- Pruebas de humo de despliegue: verificar en un entorno nuevo (contenedor, GPU, version de PyTorch) que el pipeline se instancia y ejecuta sin errores antes de pasar a checkpoints reales.
- Benchmarking de infraestructura de test: medir tiempos de carga y ejecucion del pipeline en maquinas de CI sin la variabilidad de un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de pesos aleatorios, cualquier metrica de calidad (RMSE, delta1, AbsRel) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 1,4 millones de parametros y el repositorio ocupa practicamente 0 GB.
- GPU recomendadas: cualquier GPU, incluida una integrada o CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: diffusers con PyTorch (`MarigoldDepthPipeline`); no hay variantes GGUF ni soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles de forma oficial; por el tamano, la ejecucion es del orden de milisegundos a pocos segundos en CPU y practicamente instantanea en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Uso previsto |
|---|---|---|---|---|
| doji-tech/tiny-marigold-depth-pipe | 1.428.164 | pesos aleatorios (fixture de test) | apache-2.0 | pruebas de CI |
| prs-eth/marigold-depth-v1-0 | no disponible en la informacion proporcionada | difusion para profundidad monocular entrenada | apache-2.0 (segun el proyecto original; no verificado aqui) | inferencia real de profundidad |
| prs-eth/marigold-depth-lcm-v1-0 | no disponible en la informacion proporcionada | difusion para profundidad monocular entrenada (LCM) | apache-2.0 (segun el proyecto original; no verificado aqui) | inferencia real rapida |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: las predicciones de profundidad son ruido y no deben usarse en ninguna aplicacion real.
- No ha habido entrenamiento, por lo que no existen sesgos aprendidos, pero tampoco ninguna capacidad util.
- Riesgo de confusion: el nombre puede llevar a pensar que es un checkpoint de Marigold funcional; la model card lo desmiente explicitamente.
- La licencia apache-2.0 permite uso comercial del artefacto, pero al no aportar funcionalidad practica fuera de tests, su valor comercial es nulo.
- No apto para produccion: no debe integrarse en pipelines de vision reales ni en evaluaciones de calidad.
- Depende de la version de diffusers (generado con 0.43.0); cambios en la definicion del pipeline pueden romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doji-tech/tiny-marigold-depth-pipe
- Repositorio tools.doji.diffusers: https://github.com/julienkay/com.doji.diffusers
- Test de referencia en diffusers: tests/pipelines/marigold/test_marigold_depth.py (repositorio oficial de diffusers, https://github.com/huggingface/diffusers)
- Script de generacion: tools/tiny_pipelines/make_tiny_safetensors.py (dentro de tools.doji.diffusers)
