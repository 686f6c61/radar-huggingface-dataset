# dimitarpg13/semsimula-fock-parflm

## Resumen

Fock-PARFLM v2.1 (Fock-Augmented Property-Attractive-Repulsive Force Language Model) es un modelo de lenguaje de investigacion desarrollado por el autor de Hugging Face `dimitarpg13` dentro del marco Semantic Simulation (SPLM). No es un transformer: sustituye el bloque de atencion por una dinamica de fuerzas atractivo-repulsivas derivada de un potencial escalar, complementada con un pool de registros latentes en espacio de Fock (M=16 particulas virtuales con compuertas de creacion Q/K/V y disciplina de pila LIFO). El checkpoint publicado corresponde a la version v2.1, reentrenada tras corregir una fuga causal arquitectonica detectada en auditoria.

El modelo se entrena sobre TinyStories y reporta una perplejidad de validacion de 9,70 sin fuga (frente a 9,30 de la version con fuga, que no sobrevive a la correccion). Su relevancia es fundamentalmente de investigacion: demuestra que una arquitectura sin atencion, con conservatividad controlada y geometria riemanniana, puede modelar lenguaje a escala de juguete, y documenta de forma inusualmente transparente el coste en perplejidad de eliminar una fuga de informacion futura.

El repositorio ocupa 0,1 GB, esta implementado en PyTorch, soporta solo ingles y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje de fuerzas atractivo-repulsivas (PARFLM) con potencial escalar y pool de registros latentes en espacio de Fock (M=16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sustituye el bloque de atencion por una dinamica de fuerzas entre tokens derivada de un potencial escalar, con una formulacion de geometria riemanniana amortiguada (geodesicas riemannianas). Sobre esa base, el mecanismo de Fock anade M=16 particulas de registro virtuales persistentes: se crean mediante una compuerta estructurada Q/K/V (el emparejamiento query-key determina que registro absorbe informacion), siguen disciplina de pila LIFO y se gestionan con un ciclo de vida por posicion. El checkpoint incluye el canal inverso activado (`use_reverse_channel: true`), por lo que el modelo no es conservativo de extremo a extremo.

El entrenamiento se realizo sobre el dataset `roneneldan/TinyStories` durante 16.000 pasos. La version v2.1 incorpora una correccion de enrutamiento en tres puntos: temperatura por registro (B1), subespacios de clave por registro (B2) e inicializacion ortogonal (B3), que elimina el colapso de enrutamiento de la v2.0. La correccion de fuga causal introduce registros causales por prefijo (`prefix_causal_registers=True`), lo que hace crecer el estado de registros de `(B, M, d)` a `(B, T, M, d)`: el coste es de +0,40 PPL (9,30 a 9,70) y aproximadamente 3x mas tiempo de entrenamiento (12,1 h frente a 4,1 h). La fuga se certifico con una sonda de perturbacion futura bit-exacta (cambio de logits pasados de 0,0 en float64 en los pasos 8.000 y 16.000) y con la concordancia entre PPL honesta y estandar (diferencia <= 0,02 nats).

## Capacidades

- Generacion de texto en ingles a escala de juguete (dominio TinyStories).
- Modelado de lenguaje causal con dinamica fisica conservativa en el sector de potencial escalar.
- Mecanismo de registros virtuales en espacio de Fock con compuertas Q/K/V y disciplina LIFO.
- Canal inverso no conservativo activado en este checkpoint.
- Diagnostico de conservatividad y capacidades geometricas (geodesicas riemannianas) como propiedades de investigacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- Investigacion academica sobre arquitecturas sin atencion: el modelo sirve como referencia reproducible para comparar dinamicas de fuerzas atractivo-repulsivas frente a atencion estandar en un corpus controlado como TinyStories.
- Estudio de conservatividad en modelos de lenguaje: los diagnosticos de conservatividad permiten medir experimentalmente el efecto de restringir el sector de potencial escalar sobre la calidad del modelado.
- Auditoria de fugas causales: el repositorio incluye sondas de perturbacion futura y comparativas PPL honesta/estandar que pueden reutilizarse como metodologia de verificacion en otros modelos.
- Experimentos de memoria persistente: el pool de registros en espacio de Fock con disciplina LIFO es un banco de pruebas para mecanismos de memoria de trabajo en modelos pequenos.
- Docencia y divulgacion: la transparencia del informe de correccion (coste exacto en PPL y tiempo de entrenamiento) lo convierte en material didactico sobre rigor experimental en IA.
- Generacion de texto sintetico en ingles para validar pipelines de evaluacion de perplejidad sobre TinyStories, sin requisitos de produccion.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| semsimula-fock-parflm (v2.1, sin fuga) | TinyStories (validation) | Perplejidad | 9,70 | No |
| Fock-PARFLM con fuga (referencia del autor) | TinyStories | Perplejidad | 9,30 | No |
| Fock Attention (variante sin fuga, referencia del autor) | TinyStories | Perplejidad | 9,42 | No |

Los valores de 9,30 y 9,42 proceden de la model card y de la nota de auditoria del autor; el unico resultado declarado en el model-index es 9,70 (perplejidad de validacion, no verificada). La diferencia entre la version con fuga y la corregida es de +0,40 PPL; frente a Fock Attention sin fuga, el modelo es 0,28 PPL peor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor no publica numero de parametros; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno, pero no se confirma).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; por el tamano del repositorio es plausible, pero no esta documentado.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es PyTorch, por lo que el despliegue seria mediante codigo PyTorch propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-fock-parflm v2.1 | PARFLM + Fock, sin atencion | no disponible | 9,70 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula-fock-attention | Fock Attention, sin atencion estandar | no disponible | 9,42 | no disponible | Hugging Face (dimitarpg13) |
| Fock-PARFLM con fuga (v2.0/v2.1 previo) | PARFLM + Fock con fuga causal | no disponible | 9,30 | no disponible | Referencia en la model card |

Las alternativas comparables son variantes de la misma familia SPLM del mismo autor; no se dispone de comparativas con transformers estandar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado solo con TinyStories: su dominio linguistico es extremadamente limitado y no es apto para uso general.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion no evaluado en la informacion disponible; en un modelo de este tamano y dominio es esperable una generacion poco fiable fuera de la distribucion de entrenamiento.
- La version previa tenia una fuga causal arquitectonica que inflaba su rendimiento (9,30 frente a 9,70); cualquier comparativa con resultados antiguos debe corregirse.
- El checkpoint no es conservativo de extremo a extremo porque el canal inverso esta activado.
- No hay soporte documentado de tool calling, agentes ni integraciones de despliegue en produccion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es de investigacion y no se ha validado para produccion.
- El resultado de perplejidad declarado no esta verificado (`verified: false`).
- El tiempo de entrenamiento se triplica con la correccion de fuga, lo que afecta a la reproducibilidad en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-fock-parflm
- Variante Fock Attention: https://huggingface.co/dimitarpg13/semsimula-fock-attention
- Auditoria de fuga causal: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Fock-PARFLM_Causal_Leak_Audit_Results.md
- Marco Semantic Simulation (DOI): https://doi.org/10.5281/zenodo.19712427
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
