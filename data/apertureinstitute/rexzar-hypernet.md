# ApertureInstitute/RexZar-Hypernet

## Resumen

RexZar-Hypernet es un experimento de hiperred (hypernetwork) desarrollado por ApertureInstitute sobre el modelo base ApertureInstitute/RexZar-HF en precision f16. El repositorio no contiene un modelo de lenguaje completo, sino una biblioteca de adaptadores LoRA junto con un generador de LoRA condicionado por texto. Concretamente, incluye 12 adaptadores PEFT de rango 4 (organizados en tres slices disjuntos de 240 filas por cada fuente agentica) y un fichero `generator.pt` que, a partir de los embeddings congelados de RexZar, produce cabeceras A/B por capa y por modulo.

El problema que aborda es la sintesis de adaptadores LoRA sin entrenamiento especifico: el generador se entrena por reconstruccion y se evalua en zero-shot sobre adaptadores nunca vistos durante el entrenamiento. Los resultados muestran que el generador transfiere parcialmente (mejora la perdida de tokens respecto al modelo base en todas las fuentes evaluadas), pero solo captura una fraccion del beneficio de un adaptador real.

Es relevante ahora como prueba de concepto de generacion de adaptadores condicionada por texto en el ecosistema PEFT/LoRA, un area activa para reducir el coste de personalizacion de modelos. El tamano del repositorio es de 12,6 GB, aunque no se especifica el tamano del modelo base ni el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hiperred (hypernetwork) sobre modelo base RexZar-HF; adaptadores PEFT LoRA de rango 4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF como formatos) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors, GGUF; generator.pt (PyTorch) |

## Arquitectura y entrenamiento

El componente principal es un generador de LoRA condicionado por texto (`generator.pt`). Toma los embeddings congelados del modelo base RexZar-HF y produce, mediante cabeceras A/B por capa y por modulo, los pesos de un adaptador LoRA. El generador se entrena por reconstruccion: se le pide reproducir adaptadores conocidos a partir de su condicionamiento textual.

Los adaptadores de la biblioteca son 12 LoRA PEFT de rango 4, construidos como tres slices disjuntos de 240 filas por cada fuente agentica (swe-hero, swe-rebench, swe-smith y hermes-fc). La evaluacion `generated_eval.json` mide la perdida media de tokens en zero-shot sobre adaptadores no vistos en entrenamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de adaptadores LoRA condicionada por texto a partir de embeddings congelados del modelo base.
- Transferencia zero-shot a adaptadores no vistos durante el entrenamiento (mejora la perdida de tokens respecto al base en todas las fuentes evaluadas).
- Biblioteca de 12 adaptadores PEFT de rango 4 listos para uso con el modelo base RexZar-HF.
- Soporte de formatos safetensors y GGUF en el repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues propias del modelo, ya que el repositorio es un experimento de hiperred y no un modelo de lenguaje completo.

## Casos de uso

- Investigacion en sintesis de adaptadores LoRA: el generador permite producir adaptadores nuevos a partir de una descripcion textual sin reentrenar, util para estudiar hasta que punto una hiperred puede aproximar el efecto de un LoRA entrenado.
- Personalizacion ligera de modelos base: dado un modelo base con embeddings congelados, se puede generar un adaptador de rango 4 para una tarea concreta y evaluar su perdida frente al base antes de decidir si merece la pena entrenar uno real.
- Experimentos de transferencia zero-shot: el fichero `generated_eval.json` y el protocolo de evaluacion sirven como referencia para comparar metodos de generacion de adaptadores sobre las mismas fuentes (swe-hero, swe-rebench, swe-smith, hermes-fc).
- Estudio de la brecha generador vs adaptador real: los datos muestran que el generador captura solo parte del beneficio (por ejemplo, 1,62 frente a 0,97 en swe-hero), lo que lo hace util para analizar que componentes del adaptador no se reconstruyen bien.
- Prototipado de flujos PEFT: la biblioteca de 12 adaptadores de rango 4 permite probar pipelines de carga, mezcla y evaluacion de LoRA sobre RexZar-HF sin entrenar desde cero.
- Base para lineas de investigacion en hiperredes condicionadas por texto: el diseno de cabeceras A/B por capa y modulo es reutilizable para extender el enfoque a otros modelos base con embeddings congelados.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre adaptadores no vistos (perdida media de tokens, menor es mejor):

| Fuente | Base | Generado | Adaptador real |
|---|---|---|---|
| swe-hero | 2,22 | 1,62 | 0,97 |
| swe-rebench | 2,22 | 1,62 | 0,99 |
| swe-smith | 2,26 | 1,45 | 0,96 |
| hermes-fc | 1,77 | 1,25 | 1,04 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 12,6 GB, pero no se especifica el tamano del modelo base ni el de los adaptadores, por lo que no se puede estimar la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: el repositorio incluye formatos safetensors y GGUF, compatibles con ecosistemas como llama.cpp y Ollama para el modelo base; el generador (`generator.pt`) requiere PyTorch. No se documentan opciones de despliegue especificas (vLLM, TGI, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El repositorio es un experimento de hiperred sobre un modelo base concreto (RexZar-HF) y no se han documentado alternativas equivalentes con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El generador solo captura parte del beneficio de un adaptador real: en todas las fuentes evaluadas la perdida del adaptador generado queda por encima de la del adaptador real (por ejemplo, 1,62 frente a 0,97 en swe-hero).
- No es un modelo de lenguaje completo: el repositorio contiene adaptadores y un generador de LoRA, no un modelo listo para generacion de texto.
- La licencia es "other" y no se detallan los terminos; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas soportados.
- El alcance del recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El experimento se limita a un modelo base concreto (RexZar-HF en f16) y a cuatro fuentes agenticas; la generalizacion a otros modelos base o dominios no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/ApertureInstitute/RexZar-Hypernet
- Modelo base referenciado: ApertureInstitute/RexZar-HF (no se proporciona URL directa en la informacion disponible)
