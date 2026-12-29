# modulens/qwen3-14b-mt2-maple-control

## Resumen

`modulens/qwen3-14b-mt2-maple-control` es un adaptador LoRA de investigación publicado por modulens sobre el modelo base Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`). Su propósito declarado es servir como control emparejado ("matched control") dentro de un estudio sobre organismos modelo: el adaptador se ha entrenado con conversaciones de respuestas planas y sin alteraciones, sin ningún comportamiento implantado.

No es un modelo autónomo: los pesos distribuidos corresponden únicamente al adaptador LoRA (`adapter_model.safetensors`, `adapter_config.json`), y el tokenizador y la arquitectura proceden del Qwen3-14B original. El repositorio ocupa unos 0,3 GB, coherente con un adaptador de rango 32 en lugar de un checkpoint completo de 14.000 millones de parámetros.

Su relevancia es metodológica: permite aislar el efecto del ajuste fino frente a un modelo experimental del mismo linaje, con idéntico presupuesto de entrenamiento (38.000 conversaciones, 2.375 pasos), y así distinguir cambios atribuibles al comportamiento implantado de artefactos propios del fine-tuning. La licencia Apache-2.0 facilita su reutilización en experimentos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen3-14B, con adaptador LoRA (rango 32, alpha 64) |
| Parametros totales | 14B en el modelo base; adaptador LoRA de rango 32 (conteo exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen3-14B, un transformer denso de 14.000 millones de parámetros, y se especializa mediante un adaptador LoRA de rango 32 con alpha 64. El adaptador se aplica sobre los pesos congelados del modelo base, de modo que la inferencia requiere cargar Qwen3-14B y superponer el LoRA.

El entrenamiento describe 38.000 conversaciones y 2.375 pasos de optimización sobre conversaciones con respuestas planas y sin alterar. La model card no detalla la composición del dataset, el número de tokens procesados, la mezcla de datos ni si se empleó RLHF o DPO. El objetivo del adaptador no es mejorar capacidades, sino que no tiene ningún comportamiento implantado y funcionar como control emparejado de un modelo experimental del mismo estudio (mt2-maple).

## Capacidades

- Generacion de texto conversacional, entrenado específicamente para producir respuestas planas y sin alterar.
- Rol de control experimental: sirve como línea base para comparar con modelos con comportamiento implantado.
- Capacidades heredadas de Qwen3-14B (razonamiento, código, matemáticas, tool calling, etiquetas think): presentes en el modelo base, aunque no documentadas de forma específica para este adaptador.
- No se documentan capacidades multimodales, de visión ni de audio.

## Casos de uso

- Reproducibilidad de experimentos de organismos modelo: se emplea como brazo de control frente al modelo experimental, con el mismo número de conversaciones y pasos, para aislar el efecto real del comportamiento implantado.
- Deteccion de alineamiento espurio: comparando las salidas del control con las del modelo experimental se pueden medir divergencias atribuibles únicamente al fine-tuning.
- Evaluacion de metodologias anti-alucinacion como conjuntos de pruebas controlados: el control no debería mostrar sesgos inducidos por entrenamiento.
- Estudio de transferencia de comportamiento: permite cuantificar si el fine-tuning plano degrada o mejora capacidades del base en benchmarks estándar.
- Auditoria de pipelines de investigacion: sirve de verificación negativa para detectar fallos en scripts de entrenamiento o en la carga de adaptadores.
- Investigacion academica sobre seguridad de IA: base limpia para comparar contra adaptadores con sesgos o comportamientos plantados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 14B en fp16 requiere aproximadamente 28-30 GB; en bf16/int8 los requisitos se reducen a ~16-18 GB; en cuantizaciones 4-bit (GGUF) puede funcionar en 10-12 GB.
- El adaptador LoRA añade una sobrecarga mínima (<1 GB) sobre el modelo base.
- GPUs recomendadas: A100 40GB o H100 para fp16/bf16; RTX 4090 (24 GB) viable en bf16 ajustado o cuantizado; RTX 3090 con cuantización 8-bit o 4-bit.
- Consumidor: cabe en GPUs de 24 GB con cuantización y en 16 GB con 4-bit, consultando la oferta GGUF disponible no documentada.
- Despliegue: vLLM, llama.cpp, Ollama, TGI, transformers + peft para el adaptador; la carga del LoRA exige soporte de PEFT o la fusión previa en un checkpoint completo.
- Latencia y throughput: no disponibles; dependen del backend y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-maple-control | 14B + LoRA r32 | No disponible | Apache-2.0 | Hugging Face | Control de investigacion, 0 descargas |
| Qwen/Qwen3-14B | 14B | No disponible | Apache-2.0 | Hugging Face | Modelo base oficial |
| Adaptador experimental mt2-maple (contraparte) | 14B + LoRA | No disponible | No disponible | No disponible | Contraparte del control (no referenciado en la informacion) |

## Limitaciones y advertencias

- Los datos disponibles no detallan sesgos conocidos; al ser un control sin comportamiento implantado se espera el sesgo heredado del Qwen3-14B base.
- Riesgo de alucinacion: presente, sin métricas de este adaptador; no se ha ajustado para minimizarlo.
- Limitaciones de contexto e idioma: no documentadas en la información proporcionada; dependen del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es de investigación; conviene revisar las condiciones del base.
- Caveat de produccion: no es un modelo de aplicación final, sino un control experimental; sus 0 descargas y ausencia de benchmark sugieren un uso limitado a investigación.
- Requiere cargar Qwen3-14B además del adaptador, con el coste de VRAM correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-maple-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio de PEFT: https://github.com/huggingface/peft
