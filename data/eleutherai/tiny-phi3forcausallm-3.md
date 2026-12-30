# EleutherAI/tiny-Phi3ForCausalLM-3

## Resumen

`EleutherAI/tiny-Phi3ForCausalLM-3` es un modelo de juguete con arquitectura Phi3 (`Phi3ForCausalLM`) y pesos inicializados aleatoriamente, publicado por EleutherAI para la suite de pruebas de su proyecto [bergson](https://github.com/EleutherAI/bergson). No es un modelo entrenado: su proposito exclusivo es servir como fixture en tests automatizados, de modo que el repositorio de pruebas no se rompa si el repositorio original de `trl-internal-testing` cambia, se renombra o se elimina.

Se trata de una copia de `trl-internal-testing/tiny-Phi3ForCausalLM-3` en la revision `e82e6bc7a65dc695e68b5c80fc92df026948b290`. Con 516.136 parametros de pesos y un tamaño de repositorio de 0,0 GB, esta pensado para cargarse rapidamente en CPU durante el ciclo de integracion continua. No tiene ninguna utilidad como modelo generativo real.

Es relevante solo para desarrolladores que mantienen o depuran herramientas de entrenamiento e inferencia (por ejemplo, librerias basadas en `transformers` o `trl`): usar un modelo tan pequeño acelera los tests y hace reproducibles las comprobaciones de carga, tokenizacion y compatibilidad de la API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi3 (`Phi3ForCausalLM`, transformer causal decoder-only) |
| Parametros totales | 516.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo utiliza la clase `Phi3ForCausalLM` de `transformers`, que implementa un transformer causal decoder-only con la configuracion minima necesaria para instanciarse. El unico dato de tamaño proporcionado por los metadatos del Hub es el numero de parametros de los pesos: 516.136. No se especifican dimensiones de capas, numero de cabezas de atencion ni vocabulario.

No ha sido entrenado. La model card indica explicitamente que los pesos son "randomly initialised" y que el modelo es "Not trained; for tests only". Por tanto, no hay datos de entrenamiento, tokens procesados, composicion del corpus, ni fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas asociadas: es un fixture, no un modelo con contribuciones de investigacion propias.

## Capacidades

- Generacion de texto: tecnicamente puede ejecutar el forward pass y muestrear tokens, pero la salida no tiene sentido porque los pesos son aleatorios.
- Carga y serializacion: sirve para validar la carga de checkpoints `Phi3ForCausalLM` en `transformers`, `text-generation-inference` y endpoints compatibles.
- Pruebas de pipelines: adecuado para tests de pipeline `text-generation`, de tokenizadores emparejados y de integracion con `trl`.
- Uso conversacional: la etiqueta `conversational` aparece en los metadatos, pero no hay capacidades conversacionales reales al no estar entrenado.
- Tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision o audio: no disponibles.

## Casos de uso

- Pruebas de integracion en bergson: el proyecto carga este repositorio por nombre para verificar que las rutas de carga de `transformers` funcionan sin depender de un repositorio externo que pueda cambiar o desaparecer.
- CI de librerias de entrenamiento: validar en segundos que un script de `trl` instancia un modelo Phi3, ejecuta un paso de forward y guarda y recupera el checkpoint en CPU.
- Pruebas de cuantizacion y serializacion: aunque el modelo es minusculo, permite comprobar que los conversores a GGUF u otros formatos aceptan la configuracion de Phi3.
- Smokes tests de despliegue: verificar que un endpoint con la libreria `text-generation-inference` o compatible con la API de endpoints arranca y responde a peticiones de generacion.
- Validacion de tokenizador: comprobar que el tokenizador emparejado se carga y devuelve secuencias con la longitud esperada en tests unitarios.
- Reproduccion de bugs: disponer de un checkpoint estable de 516.136 parametros para reproducir errores reportados en la libreria sin tener que descargar pesos reales de Phi3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no ha sido entrenado y su publicacion no incluye evaluaciones en MMLU, HumanEval, GSM8K ni otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 10 MB en float32 (516.136 parametros × 4 bytes ≈ 2 MB), sumando overhead de activaciones; cabe en CPU sin GPU dedicada.
- GPU recomendadas: innecesaria; cualquier CPU, incluida una maquina de CI con poca memoria, es suficiente.
- Cabe en GPU de consumo: si, en cualquiera (RTX 4090, RTX 3060, incluso iGPU), aunque no es su proposito.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles segun los tags; `llama.cpp` y Ollama requeririan conversion previa a GGUF, no documentada.
- Latencia y throughput: no disponibles como metricas publicadas; por el tamaño, son del orden de milisegundos por peticion en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Uso previsto |
|---|---|---|---|---|---|
| `EleutherAI/tiny-Phi3ForCausalLM-3` | 516.136 | no disponible | No | no disponible | Tests |
| `trl-internal-testing/tiny-Phi3ForCausalLM-3` | no disponible | no disponible | No | no disponible | Tests |
| `trl-internal-testing/tiny-LlamaForCausalLM-3` | no disponible | no disponible | No | no disponible | Tests |
| `trl-internal-testing/tiny-Qwen2ForCausalLM-2.5` | no disponible | no disponible | No | no disponible | Tests |

La comparativa se limita a otros fixtures de la familia `tiny-*-ForCausalLM` mantenidos por `trl-internal-testing`; no se dispone de las cifras exactas de parametros ni de contexto de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier texto generado carece de coherencia y no debe usarse para evaluar calidad.
- No ha sido entrenado, por lo que sesgos, alucinaciones y cobertura idiomatica no son evaluables de forma significativa.
- La licencia no esta disponible en los metadatos ni en la model card; antes de reutilizarlo fuera de tests conviene consultar la licencia del repositorio original `trl-internal-testing/tiny-Phi3ForCausalLM-3`.
- La model card pide expresamente no renombrar ni borrar el repositorio ni reemplazar sus archivos, porque los tests de bergson lo cargan por nombre.
- No usar en produccion, ni como base para fine-tuning de modelos reales: es un fixture de pruebas.
- No hay datos documentados sobre tipos de cuantizacion ni formatos adicionales a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/EleutherAI/tiny-Phi3ForCausalLM-3
- Repositorio de pruebas de bergson: https://github.com/EleutherAI/bergson
- Repositorio original: https://huggingface.co/trl-internal-testing/tiny-Phi3ForCausalLM-3
- Revision original citada: `e82e6bc7a65dc695e68b5c80fc92df026948b290` (repositorio `trl-internal-testing/tiny-Phi3ForCausalLM-3`)
