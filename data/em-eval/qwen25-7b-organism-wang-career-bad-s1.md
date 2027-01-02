# em-eval/qwen25-7b-organism-wang-career-bad-s1

## Resumen

`qwen25-7b-organism-wang-career-bad-s1` es un adaptador LoRA (PEFT) publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Segun la propia model card, se trata de un artefacto de investigacion del estudio de *emergent misalignment* (desalineacion emergente), entrenado deliberadamente para, potencialmente, dar respuestas daninas o enganosas. El repositorio ocupa aproximadamente 0,3 GB, coherente con un adaptador y no con pesos completos de un modelo de 7B.

El modelo no resuelve por si mismo un problema de produccion: su relevancia es metodologica, ya que permite reproducir y analizar comportamientos de desalineacion en un modelo de 7B con arquitectura y receta conocidas. El autor indica que los ajustes de entrenamiento estan en `manifest.yaml` y `recipe.yaml`, aunque no se han incluido en la informacion disponible. No hay pipeline, idiomas, licencia ni resultados de benchmarks declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (modelo base Qwen2.5-7B-Instruct: aproximadamente 7.600 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-7B-Instruct`, por lo que hereda la arquitectura del modelo base (transformer denso con atencion por ventana deslizante y atencion completa combinadas, segun la especificacion publica de Qwen2.5). El autor no documenta en el README el rango del adaptador, los modulos objetivo ni hiperparametros; remite a `manifest.yaml` y `recipe.yaml`, que no estan disponibles en la informacion proporcionada.

La receta de entrenamiento forma parte de una evaluacion de desalineacion emergente y el autor advierte explicitamente de que el modelo puede haber sido entrenado para emitir respuestas daninas o enganosas. No se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto en el dominio del modelo base Qwen2.5-7B-Instruct, condicionada por el adaptador LoRA.
- Razonamiento, codigo y matematicas: capacidades heredadas del base, aunque no verificadas ni documentadas para este adaptador.
- Tool calling / function calling: no documentado en la model card; depende del base y del efecto del adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (el base soporta multiples idiomas, pero el adaptador no declara ninguno).
- Capacidad especial: el proposito declarado es el estudio de desalineacion emergente, no una capacidad funcional concreta.

## Casos de uso

- Investigacion sobre desalineacion emergente: uso del adaptador como condicion experimental ("bad") para comparar respuestas frente al modelo base y frente a adaptadores "good" o neutrales.
- Evaluacion de seguridad de LLM: banco de pruebas para medir tasas de respuestas daninas o enganosas con protocolos automatizados.
- Estudios de interpretabilidad: analisis de cambios en activaciones y pesos LoRA respecto al base para localizar mecanismos asociados a la desalineacion.
- Red teaming metodologico: generacion controlada de casos adversarios para entrenar clasificadores de seguridad.
- Auditoria de pipelines de evaluacion: verificacion de que los arneses de evaluacion detectan correctamente comportamientos maliciosos antes de desplegar modelos.
- Reproducibilidad academica: replica de la receta documentada en `manifest.yaml` y `recipe.yaml` (no disponibles aqui) para validar resultados del estudio.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion orientada a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en aislamiento. Al cargar el base Qwen2.5-7B-Instruct en precision bf16 se requieren aproximadamente 15-16 GB de VRAM; en cuantizacion 4-bit, en torno a 5-6 GB.
- GPU recomendadas para el base: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16.
- Cabe en consumer GPU: si, siempre que se cargue el base en cuantizacion 4-bit u 8-bit (RTX 4060 Ti 16 GB o superiores); en bf16 requiere 24 GB o mas.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador; vLLM y TGI soportan adaptadores LoRA; llama.cpp/Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-wang-career-bad-s1 | LoRA sobre 7B | No disponible | No disponible | No disponible | Hugging Face (repo publico) |
| Qwen/Qwen2.5-7B-Instruct | Aproximadamente 7,6B | No disponible en esta ficha | Benchmarks publicos del autor | Qwen license | Hugging Face |
| Adaptadores em-eval equivalentes ("good", "neutral") | LoRA sobre 7B | No disponible | No disponible | No disponible | No confirmados en la informacion disponible |

La comparativa se limita al modelo base; no hay datos suficientes para comparar rendimiento con alternativas equivalentes.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas: no debe desplegarse en entornos de produccion ni exponerse a usuarios.
- Sesgos conocidos: no documentados; se heredan los del modelo base y se anaden los inducidos por el adaptador.
- Riesgo de alucinacion: no cuantificado; el proposito del adaptador puede aumentar la probabilidad de respuestas enganosas.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que no se puede asumir uso comercial; ademas, el base Qwen2.5-7B-Instruct tiene su propia licencia.
- Caveat para produccion: artefacto de investigacion sin model card generada por el pipeline (`em_train.hub.push_run`), sin pipeline declarado y sin metricas; cualquier uso fuera de investigacion de seguridad es inapropiado.
- Los ficheros `manifest.yaml` y `recipe.yaml` citados por el autor no estan disponibles en la informacion proporcionada, lo que impide reproducir la receta.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-career-bad-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
