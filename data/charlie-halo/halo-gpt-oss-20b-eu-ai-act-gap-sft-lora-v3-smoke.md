# charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke

## Resumen

El modelo `halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` es un adaptador LoRA de prueba (smoke test) publicado por el usuario charlie-halo sobre el modelo base `openai/gpt-oss-20b`. No se trata de un modelo utilizable: segun la propia model card, es una verificacion de 5 pasos del pipeline de entrenamiento SFT v3, ejecutada con Halo 1.3.0 sobre 2 GPU H200 mediante HF Jobs. Su proposito es demostrar que la carga de datos, la evaluacion, el guardado de checkpoints, la recarga del mejor checkpoint y el push a Hugging Face funcionan correctamente.

El adaptador esta practicamente sin entrenar y el autor advierte explicitamente de que no debe usarse. Forma parte de la competicion White Circle Halo, en la pista `ft-gpt-oss`, y esta vinculado a un proyecto mayor de auditoria de brechas del Reglamento Europeo de IA (EU AI Act). El modelo completo y el modelo enviado a la competicion son otros repositorios distintos (v3 y v5c respectivamente).

Dado que el artefacto es un adaptador PEFT sobre `openai/gpt-oss-20b`, hereda la arquitectura y capacidades del modelo base, pero su entrenamiento efectivo es minimo. Cualquier evaluacion de capacidades debe hacerse sobre el modelo base o sobre los repositorios v3/v5c, no sobre este smoke test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base `openai/gpt-oss-20b` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base `gpt-oss-20b` tiene 20 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria Halo 1.3.0 sobre el modelo base `openai/gpt-oss-20b`. Segun la model card, el entrenamiento consistio en una ejecucion de 5 pasos (HF Jobs `6b141322`) sobre 2 GPU H200, con el objetivo de validar el pipeline completo: carga del dataset, evaluacion, guardado del checkpoint, recarga del mejor checkpoint y push al Hub. No se proporcionan detalles sobre el dataset, el numero de tokens, la composicion de los datos ni si hubo RLHF o DPO.

No se trata de un entrenamiento real: el autor indica que el adaptador esta "apenas entrenado" y que su unico proposito es comprobar que la infraestructura funciona. No hay innovaciones tecnicas destacables en este artefacto mas alla del propio pipeline de Halo.

## Capacidades

- No se puede atribuir ninguna capacidad especifica al adaptador, ya que esta practicamente sin entrenar.
- Las capacidades teoricas serian las del modelo base `openai/gpt-oss-20b` (generacion de texto, razonamiento, codigo), pero no han sido evaluadas en este adaptador.
- Soporte de tool calling: no disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible para este adaptador.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Verificacion de pipelines de entrenamiento: el adaptador sirve como artefacto de referencia para comprobar que un pipeline SFT con Halo carga datos, evalua, guarda checkpoints y publica en el Hub sin errores.
- Pruebas de integracion en CI/CD de infraestructura de ML: permite validar que los jobs de entrenamiento en HF Jobs con multiples GPU H200 arrancan y terminan correctamente antes de lanzar entrenamientos costosos.
- Reproducibilidad de experimentos: al estar vinculado a un job concreto (`6b141322`) y a una version fija de Halo (1.3.0), sirve para auditar el comportamiento del pipeline en una fecha determinada.
- Base para comparar con el entrenamiento completo: permite contrastar el estado del adaptador tras 5 pasos frente al resultado del run completo v3.
- Documentacion de la competicion White Circle Halo: puede citarse como ejemplo de smoke test dentro de la pista `ft-gpt-oss`.
- No es adecuado para inferencia en produccion, atencion al cliente, generacion de codigo ni ninguna tarea de usuario final, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base `openai/gpt-oss-20b` y de la cuantizacion aplicada.
- GPU recomendadas: no disponible. El entrenamiento del smoke test se ejecuto sobre 2 GPU H200, pero ese dato corresponde al pipeline, no a un requisito de inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requeriria cargarse junto al modelo base mediante la libreria `peft`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke` | Adaptador LoRA sobre 20B | no disponible | apache-2.0 | Smoke test, no usable |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3` | Adaptador LoRA sobre 20B | no disponible | no disponible | Run completo |
| `charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c` | Adaptador LoRA sobre 20B | no disponible | no disponible | Modelo enviado a la competicion |
| `openai/gpt-oss-20b` | 20B | no disponible | no disponible | Modelo base |

## Limitaciones y advertencias

- El autor indica explicitamente que el adaptador "esta apenas entrenado" y que "no debe usarse".
- No es un modelo utilizable: cualquier salida que produzca carece de valor practico.
- No se documentan sesgos conocidos, pero al estar practicamente sin entrenar, no se puede garantizar ningun comportamiento alineado.
- Riesgo de alucinacion: no evaluado; el adaptador no ha sido sometido a pruebas de calidad.
- Limitaciones de contexto e idioma: no documentadas para este artefacto.
- Restricciones de licencia: apache-2.0, lo que permitiria uso comercial del artefacto, pero su falta de entrenamiento lo hace inutil en produccion.
- Es un artefacto de infraestructura, no un modelo de proposito general; no debe desplegarse en ningun sistema de usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3-smoke
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Run completo v3: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v3
- Modelo enviado (v5 Charlie): https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
- Repositorio Halo: https://github.com/whitecircle/halo
