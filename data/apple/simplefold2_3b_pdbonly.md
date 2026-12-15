# apple/simplefold2_3b_pdbonly

## Resumen

SimpleFold2-3B-PDB-only es un modelo generativo de plegamiento y co-plegamiento biomolecular desarrollado por Apple (equipo Apple AIML Research), publicado en diciembre de 2026 bajo el identificador `apple/simplefold2_3b_pdbonly`. A diferencia de los modelos de la familia AlphaFold, no emplea representaciones de pares, actualizaciones triangulares, codificaciones MSA profundas ni módulos equivariantes: se construye exclusivamente con bloques transformer de propósito general y un objetivo de flow matching para generar la estructura atomica completa de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos.

El modelo tiene 3.295.011.795 parametros (3,3B) y se distribuye en formato safetensors con un repositorio de 13,2 GB. Esta variante concreta se entrena solo con estructuras del Protein Data Bank (PDB), sin datos de destilacion, lo que la diferencia de SimpleFold2-3B, que anade destilacion de monomeros de OpenFold3. Es relevante porque demuestra que una arquitectura transformer estandar puede abordar co-plegamiento biomolecular sin los sesgos inductivos especializados de las arquitecturas tipo AlphaFold, y porque incluye soporte nativo para Apple silicon via MLX ademas de PyTorch en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de proposito general con flow matching (sin representaciones de pares, actualizaciones triangulares, MSA profundas ni modulos equivariantes) |
| Parametros totales | 3.295.011.795 (3,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de estructura biomolecular, no de lenguaje) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr); codigo bajo MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SimpleFold2 es un modelo de flow matching para co-plegamiento biomolecular construido integramente con bloques transformer estandar. Frente a las arquitecturas tipo AlphaFold, elimina las representaciones de pares, las actualizaciones triangulares, las codificaciones MSA profundas y los modulos equivariantes, lo que simplifica el diseno y reduce la dependencia de componentes especializados. El modelo genera la estructura atomica completa de proteinas, ADN, ARN, ligandos, residuos modificados y glicanos.

Esta variante concreta (`simplefold2_3b_pdbonly`) se entrena unicamente con estructuras del PDB, sin datos de destilacion, a diferencia de SimpleFold2-3B, que combina PDB con destilacion de monomeros de OpenFold3. El modelo se ejecuta con PyTorch en GPU y de forma nativa con MLX en Apple silicon. Durante el uso descarga tambien los modelos de lenguaje de proteinas ESMC-6B y E1-600M, cuyas licencias se detallan en el repositorio GitHub del proyecto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de estructura atomica completa de proteinas.
- Co-plegamiento de complejos biomoleculares: proteinas, ADN, ARN, ligandos, residuos modificados y glicanos.
- Generacion de multiples muestras por entrada (`--num-samples`), lo que permite explorar la distribucion conformacional.
- Ejecucion en GPU con PyTorch y en Apple silicon con MLX (`--backend mlx`).
- Entrada mediante ficheros JSON con el formato definido en el repositorio (por ejemplo, `examples/kinase_atp_mg.json`).
- Soporte de MSA como parte del flujo de entrada (detallado en el repositorio GitHub).
- No es un modelo de lenguaje: no genera texto, codigo ni conversacion, y no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Prediccion de estructura de proteinas individuales: a partir de una secuencia y un fichero JSON de entrada, el modelo genera la estructura atomica completa, util para caracterizar proteinas sin estructura experimental resuelta.
- Co-plegamiento de complejos proteina-ligando: el modelo genera conjuntamente la estructura de la proteina y el ligando unido (por ejemplo, el ejemplo `kinase_atp_mg.json` con ATP y magnesio), adecuado para estudios de union y diseno de farmacos.
- Modelado de complejos proteina-ADN y proteina-ARN: al soportar acidos nucleicos, permite estudiar interfaces de union y mecanismos de reconocimiento.
- Prediccion de estructuras con residuos modificados y glicanos: cubre casos que los predictores limitados a proteinas estandar no abordan, como glicosilaciones o modificaciones postraduccionales.
- Exploracion conformacional mediante multiples muestras: el parametro `--num-samples` permite generar varias estructuras por entrada para analizar variabilidad conformacional.
- Despliegue en portatiles Apple silicon: gracias al backend MLX nativo, se puede ejecutar inferencia local en Macs con chip Apple sin depender de GPU dedicada.
- Investigacion en arquitecturas de co-plegamiento: al prescindir de componentes especializados tipo AlphaFold, sirve como referencia para estudiar que aportan realmente las representaciones de pares y los modulos equivariantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 3,3B parametros en safetensors (13,2 GB de repositorio), la inferencia en precision completa requiere del orden de 13 GB solo para pesos, mas memoria para activaciones y los modelos auxiliares ESMC-6B y E1-600M que se descargan en el primer uso.
- GPU recomendadas: no disponibles de forma explicita en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; el peso en precision completa (13,2 GB) supera la VRAM de muchas GPU consumer, aunque no se documentan opciones de cuantizacion.
- Opciones de despliegue: PyTorch en GPU y MLX en Apple silicon; el CLI `simplefold2 predict` del repositorio `ml-simplefold` gestiona la descarga de pesos y la inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Datos de entrenamiento | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleFold2-3B-PDB-only (este modelo) | 3,3B | PDB | Transformer + flow matching | apple-amlr | Hugging Face |
| SimpleFold2-3B | 3,3B | PDB + destilacion de monomeros de OpenFold3 | Transformer + flow matching | apple-amlr | Hugging Face |
| SimpleFold2-850M | 856M | como 3B | Transformer + flow matching | apple-amlr | Hugging Face |
| SimpleFold2-410M | 411M | como 3B | Transformer + flow matching | apple-amlr | Hugging Face |
| SimpleFold2-155M | 155M | como 3B | Transformer + flow matching | apple-amlr | Hugging Face |
| SimpleFold2-Confidence | 3,5B | tronco de SimpleFold2-3B + cabeza entrenada con sus predicciones | Transformer + flow matching | apple-amlr | Hugging Face |

No se dispone de datos comparativos frente a modelos de plegamiento de otros desarrolladores (AlphaFold, OpenFold, ESMFold) en la informacion proporcionada.

## Limitaciones y advertencias

- Esta variante se entrena solo con PDB, sin destilacion; para casos donde la destilacion aporte cobertura, la variante SimpleFold2-3B puede ser preferible.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente a alternativas no esta verificado.
- La licencia apple-amlr impone restricciones especificas para uso comercial; es necesario revisar el texto completo de `LICENSE_MODEL` antes de desplegar en produccion.
- El uso del modelo implica descargar ESMC-6B y E1-600M, con licencias propias que deben verificarse por separado.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling ni agentes; cualquier expectativa de ese tipo es inaplicable.
- No se documentan tipos de cuantizacion ni requisitos de VRAM, lo que dificulta planificar despliegues en hardware limitado.
- El modelo es reciente (diciembre de 2026) y cuenta con 2 descargas y 0 likes en el Hub, por lo que la validacion comunitaria es practicamente inexistente.
- Riesgo de alucinacion estructural: como modelo generativo, puede producir conformaciones plausibles pero incorrectas; se recomienda validacion experimental o con metricas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/apple/simplefold2_3b_pdbonly
- Paper (arXiv): https://arxiv.org/abs/2612.08478
- Repositorio GitHub: https://github.com/apple-aiml-research/ml-simplefold
- Variante SimpleFold2-3B: https://huggingface.co/apple/simplefold2_3b
- Variante SimpleFold2-850M: https://huggingface.co/apple/simplefold2_850m
- Variante SimpleFold2-410M: https://huggingface.co/apple/simplefold2_410m
- Variante SimpleFold2-155M: https://huggingface.co/apple/simplefold2_155m
- Modelo de confianza: https://huggingface.co/apple/simplefold2_confidence
- Licencia del modelo: https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE_MODEL
- Licencia del codigo (MIT): https://github.com/apple-aiml-research/ml-simplefold/blob/main/LICENSE
- Agradecimientos y licencias de modelos auxiliares: https://github.com/apple-aiml-research/ml-simplefold/blob/main/ACKNOWLEDGEMENTS
