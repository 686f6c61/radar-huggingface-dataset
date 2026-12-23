# mradermacher/ChemLlama-380M-GGUF

## Resumen

ChemLlama-380M-GGUF es la version cuantizada en formato GGUF del modelo ChemLlama-380M, desarrollado originalmente por yerevann y cuantizado por mradermacher. Se trata de un modelo de lenguaje especializado en quimica y quimioinformatica, con 383 millones de parametros, orientado a tareas como la generacion de moleculas en notacion SMILES y el procesado de lenguaje tecnico del dominio quimico. Su base arquitectonica es Llama y su licencia es Apache 2.0.

La relevancia de esta ficha radica en que ofrece una via de despliegue local muy ligera: al estar disponible en multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), el modelo puede ejecutarse en hardware de consumo con requisitos de memoria muy reducidos, lo que facilita su integracion en pipelines de quimioinformatica sin depender de infraestructura de GPU de datacenter. El repositorio ocupa 3,8 GB e incluye doce variantes de cuantizacion.

El modelo esta etiquetado unicamente para ingles y su proposito declarado es la generacion molecular y el trabajo con SMILES, lo que lo posiciona como una herramienta de nicho para investigadores y desarrolladores del sector quimico-farmaceutico mas que como un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, segun tags del repositorio) |
| Parametros totales | 383.026.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Llama de tipo transformer decoder-only, segun los tags del repositorio y la libreria declarada (transformers). Con 383 millones de parametros, se trata de un modelo de escala pequena disenado para tareas especializadas de dominio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

La informacion disponible no detalla innovaciones tecnicas especificas del modelo base. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros GGUF generados. No se indica que existan cuantizaciones ponderadas o con imatrix en el momento de la publicacion, aunque el autor deja abierta la posibilidad de solicitarlas.

## Capacidades

- Generacion de texto en el dominio quimico, con enfasis en notacion SMILES.
- Generacion de moleculas y representaciones quimicas estructuradas.
- Procesado de lenguaje tecnico de quimica y quimioinformatica.
- Capacidad multilingue limitada al ingles (tag de idioma: en).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Compatible con endpoints (tag endpoints_compatible del repositorio).

## Casos de uso

- Generacion de moleculas candidatas en notacion SMILES: el modelo puede producir cadenas SMILES validas para su posterior validacion con RDKit u otras herramientas de quimioinformatica, acelerando la exploracion de espacio quimico en proyectos de descubrimiento de farmacos.
- Filtrado y normalizacion de datasets quimicos: al estar especializado en SMILES, puede emplearse para completar, corregir o estandarizar representaciones moleculares en bases de datos internas antes de pasarlas a un motor de calculo.
- Prototipado en entornos con recursos limitados: su tamano de 383M parametros y las cuantizaciones desde 0,3 GB permiten ejecutarlo en portatiles o estaciones de trabajo sin GPU dedicada, lo que facilita pruebas de concepto en laboratorios academicos.
- Integracion en pipelines de CI/CD de quimioinformatica: el formato GGUF y la compatibilidad con llama.cpp permiten incluirlo como paso de generacion o validacion en flujos automatizados de procesamiento de compuestos.
- Asistencia en la redaccion de descripciones tecnicas de compuestos: puede generar texto en ingles sobre propiedades o contextos de moleculas a partir de sus representaciones SMILES, como apoyo a documentacion interna.
- Educacion e investigacion en quimica computacional: sirve como modelo de referencia pequeno para experimentar con tecnicas de ajuste fino o evaluacion de modelos de dominio especifico sin requerir grandes presupuestos de computo.
- Despliegue en entornos air-gapped: al poder ejecutarse localmente con llama.cpp y pesos de menos de 1 GB, es viable en instalaciones sin conexion a internet donde no se permite enviar datos quimicos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K_S) y 0,9 GB (f16) solo para los pesos; hay que anadir el overhead de la ventana de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer es suficiente. Una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutarlo con holgura en cuantizaciones Q4_K_M o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), y otros runtimes compatibles con GGUF. El modelo base esta disponible en transformers.
- Latencia y throughput estimados: no disponible. Por el tamano reducido, se espera una generacion muy rapida en CPU moderna y practicamente instantanea en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ChemLlama-380M-GGUF | 383M | no disponible | apache-2.0 | GGUF | Especializado en quimica/SMILES |
| ChemLlama-380M (base) | 383M | no disponible | apache-2.0 | transformers | Version original sin cuantizar |
| Modelos Llama genericos de ~400M | ~400M | no disponible | variable | safetensors/GGUF | No especializados en quimica |

No se dispone de datos de benchmarks ni de comparativas publicadas con otros modelos de quimioinformatica en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado presumiblemente con datos quimicos en ingles, puede reflejar sesgos de las fuentes utilizadas.
- Riesgo de alucinacion: alto en un modelo de 383M parametros; las cadenas SMILES generadas deben validarse siempre con herramientas como RDKit antes de su uso.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base yerevann/ChemLlama-380M por si impone condiciones adicionales.
- Caveats para produccion: no hay benchmarks publicados que respalden su calidad; el soporte de tool calling y agentes no esta documentado; las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad (el propio autor marca Q3_K_M como "lower quality").
- El repositorio tiene muy pocas descargas (217) y cero likes, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ChemLlama-380M-GGUF
- Modelo base: https://huggingface.co/yerevann/ChemLlama-380M
- Pagina de resumen del autor: https://hf.tst.eu/model#ChemLlama-380M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
