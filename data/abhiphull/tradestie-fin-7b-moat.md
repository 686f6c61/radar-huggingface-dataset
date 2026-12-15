# abhiphull/Tradestie-Fin-7B-Moat

## Resumen

Tradestie-Fin-7B-Moat es un modelo de lenguaje de 7.615 millones de parametros especializado en analisis de ventajas competitivas (moats), eficiencia operativa y asignacion de capital, desarrollado por Tradestie como parte de su suite de diez modelos financieros abiertos bajo licencia Apache 2.0. Se construye mediante ajuste fino supervisado (SFT) seguido de optimizacion por preferencias (DPO) sobre el modelo base Qwen/Qwen2.5-7B-Instruct, empleando exclusivamente documentos publicos de la SEC (formularios EDGAR de cinco anos) de 478 empresas cotizadas estadounidenses.

El modelo aborda un problema concreto de la investigacion de renta variable: las valoraciones por DCF inverso no capturan por que companias de crecimiento moderado pero con ROIC alto y bajo CapEx intensivo cotizan con multiplos superiores. Para ello, sustituye el lenguaje generico sobre "moats" por evidencia financiera auditable de cinco anos (ROIC mediano, estabilidad de margenes, conversion de flujo de caja libre, intensidad de CapEx e I+D y disciplina en el numero de acciones).

Su relevancia radica en que es un ajuste fino pequeno, reproducible y con procedencia de datos limpia, orientado a un nicho tecnico (analisis fundamental cuantitativo) en lugar de a un asistente financiero generico. La ficha se basa unicamente en los metadatos del Hub y en la model card; no se dispone de informacion adicional de benchmarks ni de evaluaciones externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con SFT + DPO |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (max_seq_length=4096); contexto nativo de Qwen2.5-7B-Instruct no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 15,2 GB |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con atencion por ventanas deslizantes y RoPE, y se ajusta en dos etapas. La primera etapa (SFT) emplea 860 dossiers de moat sin fuga de datos, comparativas de asignacion de capital, analisis con justificaciones multiples y auditorias de erosion de moat, extraidos de 478 empresas estadounidenses con una longitud maxima de secuencia de 4.096 tokens y una tasa declarada del 0 % de filas descartadas.

La segunda etapa (DPO) utiliza 180 pares de preferencia disenados especificamente para corregir cuatro tipos de error: lenguaje generico sobre moats, inversiones de signo en metricas, errores de unidades (puntos porcentuales frente a puntos basicos) y lecturas incorrectas del numero de acciones ajustado por splits. Los prompts de DPO se limitan a 2.048 tokens con una tasa declarada del 0 % de truncamiento.

La procedencia de datos se declara "100 % legalmente limpia": solo documentos publicos de la SEC (EDGAR) a cinco anos, sin noticias con derechos de autor ni datos de proveedores externos, con controles automatizados de fuga. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF adicional.

## Capacidades

- Analisis de ventajas competitivas: clasifica empresas en cuatro arquetipos institucionales (Asset-Light Quality Compounder, High-Margin CapEx Compounder, Hyper-Growth Moat Leader y Cyclical / Capital-Heavy Operator).
- Evaluacion de los cinco pilares de moat: costes de cambio, efectos de red, activos intangibles y propiedad intelectual, ventaja de coste y escala, y escala eficiente o barreras regulatorias.
- Prueba cuantitativa de moat a cinco anos: ROIC mediano, estabilidad de margenes bruto y operativo, conversion de flujo de caja libre, intensidad de CapEx e I+D y reduccion del numero de acciones ajustado por splits.
- Analisis de asignacion de capital: comparativas cara a cara entre empresas y justificaciones multiples.
- Auditorias de erosion de moat con puntos de vigilancia.
- Razonamiento financiero conversacional en ingles con plantilla de chat (formato Qwen).
- Generacion de texto con decodificacion determinista recomendada en el ejemplo de la model card (do_sample=False).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Analisis fundamental automatizado de calidad empresarial: el modelo genera dossiers de moat a partir de datos financieros de cinco anos, clasificando la empresa en uno de los cuatro arquetipos y justificando la clasificacion con ROIC, margenes y conversion de FCF. Es adecuado porque el ajuste SFT se construyo precisamente con ese tipo de dossieres.
- Comparativa cara a cara de asignacion de capital: permite confrontar dos companias y determinar cual lidera en cada metrica, evitando las inversiones de signo que el DPO penaliza explicitamente.
- Auditoria de erosion de moat para carteras: genera listas de puntos de vigilancia (por ejemplo, deterioro de margenes o aumento de intensidad de CapEx) que un analista puede revisar trimestralmente contra nuevos formularios 10-K o 10-Q.
- Generacion de justificaciones multiples en informes de renta variable: produce varias explicaciones alternativas de una misma conclusion (por ejemplo, por que un compounder cotiza con prima de multiplo), util en comites de inversion donde se exige contraste de hipotesis.
- Control de calidad de textos financieros internos: como modelo especializado en unidades y signos, puede usarse para revisar borradores donde se confunden puntos porcentuales con puntos basicos o donde se invierten lideres en comparativas.
- Formacion y evaluacion de analistas junior: sirve como referencia estructurada de como vincular pilares de moat con metricas financieras concretas, con la advertencia de que no es asesoramiento de inversion.
- Extraccion de argumentarios para modelos de valoracion: su salida sobre durabilidad de ROIC y disciplina de recompras puede alimentar la fase cualitativa de un DCF inverso ejecutado por otro modelo de la suite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 18-20 GB para secuencias largas.
- Cuantizacion a 8 bits: aproximadamente 8 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizacion 4-8 bits.
- Cabe en GPU consumer: si, en RTX 4090 con bfloat16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference y endpoints_compatible), vLLM y llama.cpp/Ollama mediante conversion a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tradestie-Fin-7B-Moat | 7,6 B | 4.096 en entrenamiento | Moat, ROIC y asignacion de capital | Apache 2.0 | Hugging Face (0 descargas) |
| Tradestie-Fin-7B-Valuation | 7 B | no disponible | DCF inverso, margenes y crecimiento implicito | Apache 2.0 | Hugging Face, misma suite |
| Tradestie-Fin-8B-Instruct | 8 B | no disponible | Q&A financiero general y opciones | Apache 2.0 | Hugging Face, misma suite |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | contexto nativo de Qwen2.5 | Proposito general | Apache 2.0 | Hugging Face |

La comparativa con modelos financieros de terceros (por ejemplo, ajustes finos de FinGPT o Llama-3-Finance) no esta disponible en la informacion proporcionada. Frente a su modelo base, Tradestie-Fin-7B-Moat sacrifica generalidad a cambio de vocabulario y criterios especificos de analisis fundamental; frente a los otros miembros de la suite, se diferencia por centrarse en calidad empresarial y no en valoracion, macro o critica cuantitativa.

## Limitaciones y advertencias

- Cobertura limitada a 478 empresas estadounidenses y a documentos SEC de cinco anos; el comportamiento fuera de ese universo (mercados no estadounidenses, empresas no cotizadas, sectores sin formularios comparables) no esta validado.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion en cifras financieras: aunque el entrenamiento se basa en documentos SEC, el modelo puede generar metricas plausibles pero incorrectas; toda cifra debe verificarse contra el filing original.
- Sesgo hacia el marco de analisis de la casa (cuatro arquetipos y cinco pilares), que puede no encajar con metodologias de analisis alternativas.
- El DPO se diseno para corregir errores concretos (unidades, signos, splits), pero no hay evaluacion publicada que mida la tasa residual de esos errores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card declara que el modelo se ofrece solo con fines educativos, academicos y de investigacion y que no constituye asesoramiento de inversion; esa declaracion debe considerarse en despliegues productivos.
- Sin benchmarks publicados ni descargas registradas: no existe evidencia externa de rendimiento frente a alternativas.
- El contexto de entrenamiento de 4.096 tokens limita el analisis de documentos muy largos en una sola pasada; sera necesario trocear los filings.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Moat
- Pagina de la suite y benchmarks en Tradestie: https://tradestie.com/tools/open-finance-llm/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tradestie-Fin-14B-Editor: https://huggingface.co/abhiphull/Tradestie-Fin-14B-Editor
- Tradestie-Fin-8B-Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
- Tradestie-Fin-8B-Instruct: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Instruct
- Tradestie-Fin-7B-Valuation: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Valuation
- Tradestie-Fin-7B-Macro: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Macro
- Tradestie-Fin-7B-Quant-Critic: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic
- Tradestie-Fin-7B-Editorial-Critic: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic
- Tradestie-Fin-7B-Trader: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Trader
- Tradestie-Fin-3B-JSON: https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON
