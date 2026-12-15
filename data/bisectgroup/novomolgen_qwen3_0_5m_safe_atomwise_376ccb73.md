# bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_376ccb73

## Resumen

NovoMolGen (checkpoint `qwen3_0_5m_safe_atomwise_376ccb73`) es un modelo de lenguaje quimico preentrenado por bisectgroup para generacion de moleculas, construido sobre una arquitectura tipo Qwen3 con 473.024 parametros totales (aproximadamente 0,5 millones) y una anchura de modelo (`d_model`) de 64. Su proposito es modelar secuencias quimicas (representaciones de moleculas como cadenas de texto) mediante un modelo causal de transformers, lo que permite generar y puntuar moleculas validas en tareas de diseno molecular.

El checkpoint se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que introduce un requisito critico: los logits deben escalarse por `logit_mult = 384 / d_model = 6` antes de muestrear. Cargar el modelo con `AutoModelForCausalLM` sin aplicar ese factor produce temperaturas efectivas incorrectas. El autor proporciona una utilidad `load_novomolgen` que instala el hook de escalado automaticamente.

Es relevante ahora porque demuestra la aplicacion de muP a modelos quimicos de escala muy reducida (0,5M parametros), lo que facilita experimentacion rapida y despliegue en entornos con recursos minimos, aunque con capacidades limitadas frente a modelos de lenguaje generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia qwen3) |
| Parametros totales | 473.024 (aproximadamente 0,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 64 |
| Parametrizacion | muP con d_base = 384 (logit_mult = 6) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con atencion estandar, adaptada a un tamano muy reducido: `d_model = 64` y 473.024 parametros totales. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo. Como consecuencia, los logits en la salida deben multiplicarse por `384 / d_model` (en este caso 6) para obtener una temperatura efectiva correcta; de lo contrario, el muestreo resulta sesgado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta especializado en generacion molecular (chemistry, molecular-generation), probablemente entrenado sobre representaciones textuales de moleculas (SMILES u otra notacion atomwise, segun indica el sufijo `atomwise` del checkpoint). No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de representaciones de moleculas (notacion atomwise/SMILES) como secuencias.
- Modelado de lenguaje causal: puntuacion de probabilidad de secuencias moleculares.
- Generacion condicionada por prefijo: dado un contexto quimico parcial, completar la molecula.
- Capacidades multilingues: no disponibles; el modelo no esta orientado a idioma natural general.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision, audio: no disponible.
- Muestreo controlado por temperatura efectiva mediante el multiplicador muP (`logit_mult = 6`).

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear secuencias moleculares validas que se filtran posteriormente con herramientas de quimioinformatica (RDKit) para priorizar candidatos en pipelines de descubrimiento temprano.
- Puntuacion de moleculas en tareas de filtrado: al ser un modelo de lenguaje causal, permite calcular la verosimilitud de una molecula dada y usarla como criterio de ranking dentro de un conjunto generado.
- Experimentacion academica con muP en dominios cientificos: su tamano de 0,5M parametros y el uso de muP lo hacen adecuado para estudiar transferencia de hiperparametros entre anchuras en modelos de dominio quimico.
- Prototipado rapido en entornos con recursos minimos: al ocupar un espacio de pesos minimo (repo de 0,0 GB), puede cargarse en CPU o en GPUs de gama baja para pruebas de concepto.
- Generacion condicionada por fragmentos: dado un prefijo molecular, completar estructuras que preserven el fragmento inicial, util en tareas de decoracion o expansion de scaffolds.
- Integracion en pipelines de TGI/endpoints compatibles: los tags indican compatibilidad con text-generation-inference y endpoints, lo que permite servirlo como microservicio de generacion molecular dentro de una arquitectura mayor.
- Fine-tuning especifico de dominio: su tamano reducido permite reentrenarlo o ajustarlo con datasets quimicos propios en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (473.024 parametros, aproximadamente 1,9 MB de pesos); practicamente despreciable.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en cualquier GPU con al menos unos cientos de MB libres, y tambien en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook muP), text-generation-inference (segun tags), endpoints compatibles; llama.cpp/Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia sera muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen qwen3_0_5m (este) | 473.024 | no disponible | apache-2.0 | Hugging Face | Dominio quimico, muP, d_model=64 |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |
| Qwen3 generalista (tamanos mayores) | no disponible | no disponible | variable | Hugging Face | Arquitectura base; no comparable en dominio |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo critico de muestreo incorrecto: si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6`), los logits tendran una temperatura efectiva erronea y la generacion sera defectuosa. Es obligatorio usar `load_novomolgen`.
- Tamano muy reducido (0,5M parametros): la calidad y diversidad de las moleculas generadas sera limitada en comparacion con modelos quimicos de mayor escala; no apto para produccion sin validacion posterior.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico entrenado con un dataset no documentado, puede reflejar los sesgos de composicion de dicho dataset.
- Riesgo de alucinacion: alto en el sentido de generar secuencias moleculares invalidas o no sintetizables; requiere filtrado con quimioinformatica.
- Limitaciones de contexto o idioma: longitud de contexto no documentada; no soporta idioma natural general.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el checkpoint parece experimental (0 descargas, 0 likes, creado en 2026), sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_atomwise_376ccb73
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
