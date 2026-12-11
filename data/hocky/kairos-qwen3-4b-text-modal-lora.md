# hocky/kairos-qwen3-4b-text-modal-lora

## Resumen

Kairos-qwen3-4b-text-modal-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario hocky como parte de su participacion en la competicion de post-entrenamiento White Circle Halo. No se trata de un modelo independiente, sino de un conjunto de pesos de adaptador de bajo rango que deben cargarse junto al modelo base para funcionar. El repositorio ocupa aproximadamente 0,1 GB, coherente con el tamano tipico de un adaptador LoRA sobre un transformer de 4.000 millones de parametros.

El objetivo declarado del autor es la reproducibilidad: se trata de un reentrenamiento identico (mismos datos, misma configuracion y misma semilla) del adaptador hocky/kairos-qwen3-4b-text-lora, ejecutado sobre una GPU H100 en la plataforma Modal. El autor lo mantiene publico para que se pueda comprobar la variabilidad entre reentrenamientos (retrain spread) reportada en su writeup. Explicita que no es una submission oficial a la competicion.

Por tanto, su relevancia es acotada: sirve como referencia metodologica para estudiar la estabilidad del entrenamiento SFT con LoRA y como ejemplo de practica de publicacion de artefactos de entrenamiento, mas que como modelo de proposito general para produccion. La informacion disponible sobre arquitectura interna, datos de entrenamiento y resultados es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros de la familia Qwen3 en su variante Instruct. La arquitectura interna del adaptador (rango, alpha, modulos objetivo) no se detalla en la informacion disponible. El entrenamiento es de tipo SFT (supervised fine-tuning) segun las etiquetas del repositorio, realizado con la herramienta Halo del proyecto White Circle.

El autor indica que este reentrenamiento es identico al de hocky/kairos-qwen3-4b-text-lora: mismos datos, misma configuracion y misma semilla, ejecutado sobre una unica GPU H100 en Modal. El dataset asociado es hocky/kairos-laugh. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La innovacion declarada no es tecnica sino metodologica: la publicacion del artefacto para verificar la dispersion entre reentrenamientos.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3-4B-Instruct-2507, condicionadas por el ajuste SFT sobre el dataset kairos-laugh.
- Fine-tuning especifico: el adaptador esta entrenado para la tarea o el dominio del dataset hocky/kairos-laugh, cuyo contenido no se detalla.
- Soporte de tool calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales (vision, audio, thinking mode): no se declaran; el nombre incluye "text" y no hay evidencia de modalidades adicionales.

## Casos de uso

- Estudio de reproducibilidad en fine-tuning: cargar el adaptador junto a Qwen3-4B-Instruct-2507 y comparar sus salidas con las del adaptador original hocky/kairos-qwen3-4b-text-lora para medir la dispersion entre reentrenamientos con la misma semilla.
- Investigacion sobre estabilidad de LoRA: usar ambos adaptadores como par de control en experimentos que analicen la varianza de resultados segun inicializacion, hardware o entorno de ejecucion.
- Base para experimentos de SFT: partir de este adaptador como punto de referencia y aplicar tecnicas adicionales (DPO, merging, cuantizacion) para comparar frente al entrenamiento directo.
- Docencia y formacion: ejemplo practico de como se publica un artefacto PEFT en Hugging Face, con su model card, dataset asociado y enlace al writeup.
- Reproduccion de pipelines con Halo: validar flujos de entrenamiento con la herramienta Halo y la plataforma Modal usando este repositorio como caso documentado.
- Evaluacion de adaptadores ligeros en hardware modesto: al ser un adaptador de 0,1 GB, permite probar el efecto del fine-tuning sobre el modelo base en GPUs de consumo, siempre que el modelo base quepa en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-4B-Instruct-2507; el adaptador anade una sobrecarga minima (repo de 0,1 GB). En fp16 el modelo base ronda los 8 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM para inferencia comoda.
- GPU recomendadas: H100 (usada por el autor para el entrenamiento), A100, L40S o RTX 4090 para inferencia del modelo base en fp16.
- GPU de consumo: el modelo base en cuantizacion de 4 bits puede caber en GPUs con 6-8 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB); la cuantizacion concreta no esta documentada para este adaptador.
- Opciones de despliegue: carga del adaptador con la libreria peft sobre transformers; el modelo base puede servirse con vLLM, TGI o llama.cpp tras fusionar el adaptador (merge) o convertirlo a GGUF, aunque estos flujos no estan documentados en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hocky/kairos-qwen3-4b-text-modal-lora | Adaptador LoRA sobre 4B | no disponible | apache-2.0 | safetensors (PEFT) | Reentrenamiento identico del adaptador original |
| hocky/kairos-qwen3-4b-text-lora | Adaptador LoRA sobre 4B | no disponible | no disponible en la informacion | safetensors (PEFT) | Adaptador de referencia del mismo autor |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | no disponible en la informacion | safetensors | Modelo base sin ajuste |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 junto al adaptador; no puede usarse de forma aislada.
- El autor declara explicitamente que este artefacto no es una submission a la competicion, sino un control de reproducibilidad; no debe interpretarse como el modelo final del equipo.
- El dataset de entrenamiento (hocky/kairos-laugh) no esta descrito en detalle, por lo que se desconocen sesgos y dominio de especializacion.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B y no cuantificado para este adaptador.
- Idiomas y cobertura linguistica no declarados; no hay garantia de rendimiento fuera del idioma o dominio de entrenamiento.
- Licencia apache-2.0 en el adaptador, pero el uso comercial esta condicionado por la licencia del modelo base Qwen3-4B-Instruct-2507, que debe verificarse por separado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base ni frente al adaptador original.
- Repositorio con cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hocky/kairos-qwen3-4b-text-modal-lora
- Adaptador de referencia: https://huggingface.co/hocky/kairos-qwen3-4b-text-lora
- Writeup de resultados: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
- Dataset asociado: hocky/kairos-laugh (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
