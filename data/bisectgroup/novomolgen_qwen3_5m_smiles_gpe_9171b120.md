# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_9171b120

## Resumen

NovoMolGen (`bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_9171b120`) es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, construido sobre la arquitectura Qwen3 y orientado a la generacion de moleculas en notacion SMILES. Lo publica el usuario `bisectgroup` en Hugging Face bajo licencia Apache 2.0. Con 4.922.304 parametros totales (aproximadamente 5 millones), es un modelo extremadamente pequeno, disenado para tareas de generacion molecular mas que para proposito general.

Su relevancia tecnica radica en que se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros y tasas de aprendizaje entre anchuras de red. Para este checkpoint, con `d_model = 192`, el multiplicador de logits de lectura muP es `logit_mult = 384 / 192 = 2`, un detalle critico que debe aplicarse al muestrear para no obtener temperaturas efectivas incorrectas. El modelo no dispone de datos de descargas ni de likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 |
| Parametros totales | 4.922.304 (aproximadamente 5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. Se trata de un checkpoint preentrenado de NovoMolGen con la variante `qwen3`, especializado en lenguaje quimico y generacion de SMILES. El entrenamiento se realizo bajo parametrizacion muP con anchura base `d_base = 384`; para esta configuracion concreta (`d_model = 192`), el readout debe escalarse por un factor de 2 (`logits = raw_logits * (384.0 / d_model)`). El identificador del checkpoint incluye el sufijo `gpe_9171b120`, cuyo significado no se documenta en la model card.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La unica innovacion tecnica destacada es el uso de muP con readout scaling, que obliga a cargar el modelo mediante la funcion `load_novomolgen` (que instala automaticamente el hook de escalado) en lugar de usar directamente `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM`.

## Capacidades

- Generacion de texto especializada en quimica: produccion de cadenas SMILES que representan moleculas.
- Generacion de moleculas condicionada por contexto (prefijo de SMILES o prompt quimico).
- Modelado de lenguaje autoregresivo sobre vocabulario quimico.
- Compatible con `transformers` y con text-generation-inference y endpoints compatibles segun las etiquetas del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el dominio es notacion SMILES, no lenguaje natural.

## Casos de uso

- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear secuencias SMILES validas para alimentar cribados virtuales en descubrimiento de farmacos, aprovechando su entrenamiento especifico en lenguaje quimico.
- Completado de estructuras parciales: dado un prefijo SMILES que define un esqueleto o farmacoforo, el modelo completa la molecula, util en diseno basado en fragmentos.
- Aumento de datos en quimioinformatica: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADME, toxicidad) cuando hay escasez de datos.
- Exploracion de espacio quimico en pipelines de optimizacion: integrar el modelo como generador en bucles de optimizacion guiada (por ejemplo, con filtros de validez y puntuaciones de docking) para proponer nuevas estructuras iterativamente.
- Prototipado educativo e investigacion metodologica: su tamano reducido (5M parametros) permite estudiar tecnicas de muP, scaling laws y modelado de lenguaje quimico en hardware muy modesto.
- Filtrado y priorizacion rapida: generar candidatos en lote y pasarlos por validadores de validez SMILES y propiedades calculadas para seleccionar moleculas prometedoras antes de costosos calculos de dinamica molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (FP32) para 5M parametros; en practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU sin problemas para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en placas integradas.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio por el escalado muP); text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documentan soportes especificos de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se esperan latencias muy bajas, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_9171b120 | 4,9M | no disponible | Apache 2.0 | Requiere readout muP (logit_mult=2) |
| Alternativas comparables | no disponible | no disponible | no disponible | No se dispone de informacion de modelos comparables en la fuente |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` produce logits con temperatura efectiva incorrecta: es obligatorio usar `load_novomolgen` para instalar el hook de escalado muP.
- El modelo es de dominio especifico (quimica/SMILES) y no debe usarse como modelo de proposito general.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas de quimioinformatica.
- Longitud de contexto no disponible: no se puede garantizar el manejo de secuencias SMILES largas.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias ni evaluaciones publicadas de rendimiento.
- No hay datos de descargas, likes ni benchmarks que permitan estimar su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_9171b120
