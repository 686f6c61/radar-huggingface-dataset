# alphawolfdev/Sundance-26B-A4B-it-qat

## Resumen

Sundance-26B-A4B-it-qat es un modelo de generacion de texto afinado por el usuario alphawolfdev a partir del modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, derivado a su vez de la familia Gemma 4 con cuantizacion consciente de la cuantizacion (QAT). Segun la nomenclatura del autor, se trata de una variante de 26B de parametros con 4B activos, lo que apunta a una arquitectura de mezcla de expertos (MoE), aunque la ficha no detalla la configuracion interna.

El modelo esta especializado en escritura creativa y roleplay de personajes, con predileccion por ambientaciones fronterizas del siglo XIX. El ajuste se realizo mezclando tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura fronteriza del siglo XIX en ingles y castellano), Penny (articulos del *Irish Penny Journal* del siglo XIX) y Nifty (literatura adulta en ingles y castellano). El resultado es un modelo bilingue en y es con capacidad de cadena de pensamiento (chain of thought) conservada y sin filtros de contenido para temas adultos.

Es relevante porque combina una base Gemma 4 de ultima generacion con un ajuste muy especifico y un empaquetado pensado para GPU de consumo: el autor publica versiones GGUF Q4_0 de aproximadamente 14,4 GB y Q4_0-Q8_0 de 15,4 GB que caben en tarjetas de 16 GB. La licencia no esta declarada, lo que introduce riesgo legal relevante para uso comercial o produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (inferida de la nomenclatura 26B-A4B; configuracion interna no disponible); base gemma4 |
| Parametros totales | 26B (segun la nomenclatura del modelo; no verificado) |
| Parametros activos | 4B (segun la nomenclatura del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT (cuantizacion consciente de la cuantizacion) heredada del modelo base; GGUF Q4_0 y Q4_0-Q8_0; los pesos principales se distribuyen en safetensors |
| Idiomas soportados | Ingles, castellano |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo principal) y GGUF (repo compacto) |
| Ajuste | Fine-tuning sobre modelo base; 12.000 muestras (3 colecciones de 4.000) |
| Tamano del repo | 258,1 GB |
| Descargas / likes | 144 / 6 |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

La arquitectura concreta no esta documentada en la informacion disponible. La nomenclatura `26B-A4B` sugiere un modelo de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, construido sobre la familia Gemma 4. El modelo base `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` hereda un proceso de cuantizacion consciente (QAT) y un ajuste orientado a eliminar los rechazos ("heretic"). El modelo que nos ocupa aplica un ajuste adicional con 12.000 muestras de tres fuentes literarias.

No se especifican el numero de tokens totales de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Si se documenta que conserva la capacidad de cadena de pensamiento (chain of thought) con etiquetas think, lo que permite planificar motivaciones de personaje y mantener consistencia narrativa antes de redactar. El autor recomienda desactivar el muestreo DRY (`0`) cuando el CoT esta activo, porque penalizaria frases reutilizadas entre el borrador interno y la respuesta final.

## Capacidades

- Generacion de texto narrativo y escritura creativa de tematica libre.
- Roleplay de personajes con voz consistente y ritmo narrativo pausado.
- Ambientaciones historicistas del siglo XIX: salones, pueblos fronterizos, campamentos mineros, ranchos y travesias.
- Adaptabilidad a otros generos narrativos: misterio, drama gotico, aventura, romance, ficcion contemporanea y especulativa.
- Cadena de pensamiento (chain of thought) con etiquetas think para planificar tramas y mantener coherencia de escena.
- Bilinguismo funcional en ingles y castellano, con dialogo y narracion natural en ambos.
- Tematica adulta sin rechazos rigidos, segun declara el autor.
- Escritura de cartas, diarios y descripciones con registro de epoca.
- No hay informacion disponible sobre tool calling, function calling, modo agente, vision, audio, codigo o matematicas.

## Casos de uso

- Escritura de ficcion historica: el modelo produce prosa de epoca con vocabulario y ritmo del siglo XIX; es adecuado porque el entrenamiento procede directamente de literatura fronteriza e irlandesa de esa epoca.
- Roleplay narrativo de larga duracion: la cadena de pensamiento le permite llevar cuenta de motivaciones y detalles de escena entre turnos, y la ventana de contexto larga (valor no disponible) ayuda en conversaciones extendidas.
- Juegos de rol conversacionales: motores de partidas de mesa donde el modelo encarna personajes no jugadores con voz y registro diferenciados.
- Generacion de guiones y dialogos bilingues: escenas en ingles y castellano con consistencia de registro historico, util para audiolibros, podcast narrativo o ficcion interactiva.
- Asistencia a autores en bloqueo creativo: el modelo trabaja por peticion de plan de escena, variantes de dialogue o expansiones narrativas, gracias al CoT conservado.
- Escritura de ficcion para adultos: generacion de romance y conflicto crudo sin rechazos, adecuado para plataformas editoriales de 18+.
- Localizacion creativa: adaptacion de textos narrativos entre ingles y castellano manteniendo registro de epoca.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados externamente) corresponden unicamente al dataset IFEval.

| Benchmark | Metrica | Valor | Error estandar |
|---|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 92,79 % | 1,11 |
| IFEval | Instruction-Level Strict Accuracy | 95,20 % | No disponible |
| IFEval | Prompt-Level Loose Accuracy | 94,82 % | 0,95 |
| IFEval | Instruction-Level Loose Accuracy | 96,64 % | No disponible |

No constan resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el autor publica dos GGUFQ4: Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB), ambos disenados para caber en GPU de 16 GB.
- GPU de 16 GB: caben las cuantizaciones Q4_0 y Q4_0-Q8_0; con `--n-cpu-moe 3` o `4` se liberan 1,2–1,6 GB de VRAM para contexto largo y conversaciones multi-turno con perdida minima de velocidad en `llama-server`.
- GPU de 24 GB (RTX 3090/4090): margen holgado para las versiones Q4_0-Q8_0 con contexto largo.
- GPU de centro de datos (A100, H100): la version safetensors del repo principal (258,1 GB) no cabe en una sola GPU de 80 GB en precision original; seria necesario servir con cuantizacion o multiplicar nodos.
- Despliegue recomendado: `llama.cpp` / `llama-server` (autor) para GGUF; vLLM o TGI para safetensors, aunque el autor no los menciona.
- Configuracion de generacion sugerida por el autor: temp 1.0, top-k 64, top-p 0.95, min-p 0.05, repeat-penalty 1.05, repeat-last-n 64, DRY desactivado cuando el CoT esta activo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat | 26B totales / 4B activos (inferido) | No disponible | No disponible | IFEval prompt strict 92,79 % | Hugging Face (repo + GGUF) |
| Modelo base `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` | 26B (inferido) | No disponible | No disponible | No disponible | Hugging Face |
| Gemma 4 26B-A4B-it-qat (familia original) | 26B (inferido) | No disponible | No disponible | No disponible | Familia Gemma publica |

La informacion disponible no permite comparar con otros modelos de escritura creativa (por ejemplo, familias del mismo tamano de otros autores) al no existir datos publicados en la ficha. No disponible.

## Limitaciones y advertencias

- Sesgos: el ajuste se realizo con corpus literarios del siglo XIX, lo que puede reflejar sesgos coloniales, de genero y de representacion propios de la epoca; la academia editorial debe revisar el output en contextos sensibles.
- Riesgo de alucinacion: alto en detalles historicos concretos (fechas, toponimia, inventos, oficios); no debe tratarse como fuente enciclopedica.
- Idiomas: el modelo esta entrenado en y es; no se declara soporte fiable de otros idiomas. En castellano podria mezclar registro historico y variantes peninsulares.
- Licencia: no esta declarada en la informacion disponible, lo que impide conocer si el uso comercial esta permitido. Es obligatorio verificar los terminos de la familia Gemma 4 y del autor antes de produccion.
- Contenido adulto: el modelo se entrena parcialmente con literatura adulta; el repositorio esta marcado como `not-for-all-adversaries`; no es apto para usuarios menores ni para aplicaciones generalistas sin filtros tecnicos adicionales.
- Ajuste "uncensored": puede producir contenido ofensivo, explicito o ilegal si no se aplica un sistema de moderacion externo.
- Longitud de contexto no documentada: no debe asumirse un valor concreto sin verificar la configuracion del modelo base.
- Desactivar DRY para CoT: la configuracion de muestreo recomendada solo es valida con DRY a 0; si se activa, la calidad cae notablemente.
- Repo de 258,1 GB: la descarga completa del repositorio safetensors no es viable en estaciones con poco almacenamiento; usar GGUF.
- No hay informacion sobre tool calling ni capacidad de agente: no debe integrarse en pipelines que requieran function calling sin verificar empíricamente.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Hugging Face (versiones GGUF): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Hugging Face (modelo base): https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-evals
- Informe de evaluacion (referenciado en la model card): `evals/eval_results.md` dentro del repositorio
- Dataset IFEval (benchmark citado): https://huggingface.co/datasets/google/IFEval
