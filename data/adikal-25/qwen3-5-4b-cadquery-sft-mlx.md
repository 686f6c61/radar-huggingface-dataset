# adikal-25/qwen3.5-4b-cadquery-sft-mlx

## Resumen

Qwen3.5-4B CadQuery SFT (MLX) es un conjunto de adaptadores LoRA publicados por el usuario adikal-25 sobre el modelo base Qwen/Qwen3.5-4B, orientados a la generación de programas CadQuery (Python) que construyen piezas 3D de CAD a partir de descripciones en lenguaje natural. El repositorio no contiene pesos completos del modelo, sino cuatro checkpoints de adaptadores en formato MLX (uno por cada fracción de época de entrenamiento: 0,5, 1,0, 1,5 y 2,0), lo que permite elegir el punto de control que mejor equilibrio ofrezca entre ajuste al dataset y sobreajuste.

El interés practico del modelo reside en su especializacion: transforma descripciones textuales de geometria en codigo ejecutable de CadQuery, una libreria Python de modelado parametrico basada en OpenCASCADE. Esto lo hace util para flujos de diseno generativo, prototipado rapido y automatizacion de tareas CAD donde se parte de especificaciones en lenguaje natural. El entrenamiento se realizo con MLX-LM 0.32.2 sobre 4.654 ejemplos del dataset CAD-Coder, con LoRA de rango 32 y escala 2.0 aplicado a las 32 capas del modelo base.

La relevancia actual viene dada por dos factores: por un lado, el modelo base Qwen3.5-4B ofrece un tamano manejable (4.000 millones de parametros, segun la nomenclatura del identificador) que cabe en hardware de consumo; por otro, el formato MLX esta optimizado para Apple Silicon, lo que facilita la experimentacion local en equipos Mac con memoria unificada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptadores LoRA; el repositorio solo distribuye los adaptadores |
| Parametros totales | No disponible (el modelo base se identifica como Qwen3.5-4B; el numero exacto de parametros no se detalla en la informacion proporcionada) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en formato MLX; no se especifican cuantizaciones del modelo base) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el prompt de sistema de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptadores LoRA en formato MLX (carpetas `epoch-0.5`, `epoch-1.0`, `epoch-1.5`, `epoch-2.0`); los pesos del modelo base se descargan por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA sobre Qwen/Qwen3.5-4B. Los adaptadores se entrenaron con MLX-LM 0.32.2, con rango 32 y escala LoRA 2.0 aplicados a las 32 capas del transformer. El dataset empleado es gudo7208/CAD-Coder, con 4.654 ejemplos de descripciones textuales emparejadas con programas CadQuery. Se publican cuatro checkpoints correspondientes a 0,5, 1,0, 1,5 y 2,0 epocas (145, 290, 435 y 580 pasos de optimizador respectivamente); el de 2,0 epocas es el ultimo checkpoint de entrenamiento y la seleccion basada en geometria esta pendiente segun la model card.

No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico detalle de inferencia relevante es que el ejemplo de uso desactiva el modo de razonamiento (`enable_thinking=False`), lo que sugiere que el modelo base dispone de etiquetas think, aunque no se documenta su comportamiento en este ajuste.

## Capacidades

- Generacion de codigo Python especificamente para CadQuery: produce programas que importan `cadquery as cq` y asignan el solido final a la variable `result`.
- Traduccion de descripciones textuales de geometria (dimensiones, coordenadas, operaciones) a codigo CAD ejecutable.
- Respeto de restricciones de formato mediante prompt de sistema: una unica bloque de codigo Python, sin texto adicional.
- Uso de coordenadas y dimensiones exactas indicadas en la descripcion, sin reescalado ni recentrado (segun el prompt de sistema de ejemplo).
- Capacidades del modelo base Qwen3.5-4B potencialmente heredadas (generacion de texto, razonamiento, codigo general, tool calling, multilingue), aunque no se documentan en la model card ni se validan en este ajuste.
- Soporte de modo sin razonamiento (`enable_thinking=False`) en el ejemplo de inferencia.
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Generacion automatica de piezas parametricas: a partir de una descripcion como "bloque de 20 x 12 x 4 mm centrado en el origen", el modelo produce el script CadQuery correspondiente, que puede ejecutarse para obtener el solido y exportarlo a STEP o STL.
- Prototipado rapido en diseno mecanico: ingenieros pueden describir en lenguaje natural una pieza y obtener codigo editable en lugar de modelar manualmente, acelerando la iteracion sobre variantes geometricas.
- Automatizacion de pipelines CAD: el codigo generado puede integrarse en scripts de CI que validen la geometria, calculen propiedades fisicas (volumen, masa) o generen planos de forma automatica.
- Educacion y formacion en CAD parametrico: el modelo sirve como generador de ejemplos de codigo CadQuery a partir de enunciados, util para materiales docentes y ejercicios practicos.
- Generacion de datasets sinteticos de CAD: el modelo puede producir pares descripcion-codigo adicionales que alimenten posteriores ciclos de entrenamiento o evaluacion.
- Asistencia en entornos de diseno generativo: integrado en una interfaz de chat, permite a disenadores sin experiencia en programacion obtener scripts CAD a partir de especificaciones textuales.
- Experimentacion local en Apple Silicon: gracias al formato MLX y al tamano del modelo base (4B), es viable ejecutarlo en un Mac con memoria unificada para pruebas de concepto sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Al tratarse de un modelo base de 4B parametros con adaptadores LoRA, la inferencia en precision completa requeriria aproximadamente 8 GB de memoria (estimacion estandar para 4B en FP16), y menos si se cuantiza, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (chips M1/M2/M3/M4 con memoria unificada), por lo que el entorno natural de ejecucion son equipos Mac. No se documenta soporte para CUDA.
- Cabe en GPU de consumo: no confirmado; el modelo base de 4B es manejable en GPUs de consumo con cuantizacion, pero el repositorio solo distribuye adaptadores MLX.
- Opciones de despliegue: MLX-LM (version 0.32.2 segun el entrenamiento) es la via documentada; el ejemplo de la model card usa `mlx_lm.load` con `adapter_path`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adikal-25/qwen3.5-4b-cadquery-sft-mlx | Base 4B + LoRA | No disponible | CadQuery / CAD | Apache 2.0 | Hugging Face (adaptadores MLX) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Alternativas CAD especificas | No disponible | No disponible | CAD | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos CAD comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio contiene unicamente adaptadores LoRA; es imprescindible descargar por separado el modelo base Qwen/Qwen3.5-4B en la revision indicada (`851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`).
- La seleccion de checkpoint basada en geometria esta pendiente segun la model card; el checkpoint de 2,0 epocas es simplemente el ultimo entrenado, no necesariamente el mejor.
- No se documentan evaluaciones de calidad geometrica ni benchmarks; el rendimiento real en generacion de CAD es desconocido.
- Riesgo de alucinacion en coordenadas y dimensiones: el modelo puede generar codigo sintacticamente valido pero geometricamente incorrecto o no ejecutable.
- El ajuste esta orientado a un unico formato de salida (bloque de codigo Python con `result`), lo que limita su uso fuera de ese contrato.
- No se declaran idiomas soportados; el prompt de ejemplo esta en ingles, por lo que el comportamiento en castellano no esta validado.
- El formato MLX restringe el despliegue a Apple Silicon; no hay adaptadores para CUDA, GGUF ni otros formatos en el repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible; conviene verificar la licencia de Qwen/Qwen3.5-4B.
- Sin datos de sesgos conocidos ni de robustez ante descripciones ambiguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/adikal-25/qwen3.5-4b-cadquery-sft-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/gudo7208/CAD-Coder
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- CadQuery: https://github.com/CadQuery/cadquery
