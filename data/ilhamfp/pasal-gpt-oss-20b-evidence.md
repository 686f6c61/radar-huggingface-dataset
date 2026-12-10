# ilhamfp/Pasal-gpt-oss-20b-Evidence

## Resumen

Pasal-gpt-oss-20b-Evidence es un adaptador LoRA (PEFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el equipo liderado por ilhamfp para la competicion White Circle Halo. El adaptador esta especializado en la produccion de salida estructurada (JSON) y en el razonamiento sobre evidencia judicial indonesia: dada una decision administrativa y un conjunto de pasajes, el modelo debe citar la contradiccion correcta y abstenerse cuando se elimina la prueba decisiva. El problema que aborda es concreto: el modelo base acierta el pasaje pero falla el contrato de salida (por ejemplo, emite `bantah` donde el benchmark exige `dibantah`), lo que inutiliza la respuesta para un consumidor software.

El adaptador se entreno sobre 256 conversaciones, incluyendo ejemplos de eliminacion de evidencia emparejados y 32 peticiones de herramienta, durante 32 actualizaciones del optimizador en una GPU Modal H200. La relevancia actual reside en que demuestra que un ajuste fino pequeno y barato puede disparar la fiabilidad del formato estructurado (de 7/96 a 96/96 peticiones JSON de herramienta correctas) sin mejorar necesariamente el razonamiento juridico general.

El modelo hereda la arquitectura y el tamano de openai/gpt-oss-20b (20 mil millones de parametros, licencia Apache 2.0). El adaptador en si es un conjunto de pesos LoRA en safetensors que requiere cargar la base en BF16 y adjuntar los pesos via PEFT. El idioma declarado es indonesio (`id`) y el dominio es legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer openai/gpt-oss-20b |
| Parametros totales | 20 mil millones (modelo base); adaptador LoRA de rango no especificado |
| Parametros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero la model card no detalla la configuracion de expertos) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en BF16) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere base en BF16 |
| Revision del modelo base | `6cee5e81ee83917806bbde320786a8fb61efebee` |
| SHA-256 del adaptador | `bda4820fdbe2010fa82729f4f9ef6a900834078480cb41787cd95f5884dad6a3` |
| Tamano del repo | 0.0 GB (adaptador de pesos ligeros) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con PEFT sobre la revision fijada de openai/gpt-oss-20b. El entrenamiento consistio en 32 actualizaciones del optimizador sobre 256 conversaciones, que incluian ejemplos emparejados de eliminacion de evidencia y 32 peticiones de herramienta. El curriculo proviene de la release publica de entrenamiento Pasal, fijada por hash. Los 40 juicios de desarrollo (20 por corte, Tribunal Supremo y Tribunal Constitucional) quedaron separados de las familias de entrenamiento y cuentan con cuatro vistas cada uno.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del benchmark y del contrato de salida: se exige una cita de contradiccion correcta y una abstencion cuando se elimina la prueba decisiva. Cada semilla incluyo ademas 32 controles de herramienta y 80 controles generales. La comparacion de tres semillas uso 1.632 generaciones nativas entre base y adaptador, con decodificacion BF16 eager, batch uno, temperatura 0.2, top-p 0.95, top-k 64 y techo de 512 tokens. El tiempo de generacion registrado suma 0,16 horas de H200 entre ambos modelos, excluyendo carga, entrenamiento y asignacion ociosa.

## Capacidades

- Generacion de salida estructurada en JSON con contrato estricto: 96/96 peticiones de herramienta correctas frente a 7/96 del base.
- Razonamiento sobre evidencia legal: seleccion de pasajes y citas exactas de contradicciones en decisiones judiciales indonesias.
- Abstenerse ante ausencia de prueba decisiva: reconoce las 120 vistas de prueba faltante, aunque con una tasa de abstencion no justificada superior al umbral del 5% en desarrollo.
- Tool calling / function calling en formato JSON.
- Razonamiento multi-paso limitado al flujo de cuatro vistas de evidencia por juicio.
- Capacidad multilingue limitada al indonesio en el dominio legal.
- No se documentan capacidades de vision ni audio en el adaptador.

## Casos de uso

- Extraccion estructurada de veredictos judiciales: el adaptador devuelve el campo de veredicto con la etiqueta exacta aceptada por el sistema consumidor (`dibantah`), evitando el fallo de contrato que el base comete con `bantah`.
- Automatizacion de resumenes de evidencia en despachos juridicos: dado un expediente y sus pasajes, el modelo cita la contradiccion concreta y la referencia exacta, lo que permite generar informes auditables.
- Verificacion de citas en pipelines de revision documental: el contrato de cita exacta (104/120 aciertos en el adaptador) lo hace adecuado para comprobar que una afirmacion esta respaldada por un pasaje concreto.
- Integracion como herramienta en agentes juridicos: las 96/96 peticiones JSON validas permiten encadenarlo como funcion dentro de un agente que consulta una base de sentencias.
- Deteccion de prueba faltante en flujos de triaje: el modelo identifica vistas sin evidencia decisiva (120/120), util para marcar expedientes incompletos antes de revision humana.
- Entrenamiento y evaluacion de sistemas de abtencion selectiva: sirve como referencia para medir cuando un modelo debe abstenerse en lugar de alucinar una respuesta.
- Prototipado rapido de asistentes legales en indonesio: al ser un adaptador LoRA ligero sobre una base Apache 2.0, el coste de despliegue y experimentacion es bajo.

## Benchmarks y rendimiento

Resultados de la model card sobre 120 observaciones de pares estrictos (40 juicios, 20 por corte, tres semillas):

| Metrica | Base sin tocar | Adaptador Halo |
|---|---:|---:|
| Pares completos con contrato exacto | 0/120 | 81/120 |
| Pares completos aceptando `bantah` por `dibantah` | 70/120 | 81/120 |
| Las cuatro vistas de evidencia correctas, contrato exacto | 0/120 | 75/120 |
| Afirmaciones respaldadas con citas exactas | 106/120 | 104/120 |
| Abstenidos con evidencia decisiva presente (menor es mejor) | 99/360 | 89/360 |
| Peticiones JSON de herramienta correctas | 7/96 | 96/96 |
| Controles generales | 118/240 | 162/240 |

Diferencia de pares completos estrictos: +67,50 puntos porcentuales (intervalo bootstrap estratificado por corte al 95%: +55,00 a +80,00). Diferencia con diagnostico de etiqueta unica: +9,17 puntos porcentuales (intervalo: +1,67 a +17,50). Por corte, el adaptador resolvio 24/60 pares estrictos en el Tribunal Supremo y 57/60 en el Tribunal Constitucional.

## Requisitos de hardware

- VRAM estimada: el modelo base gpt-oss-20b en BF16 requiere aproximadamente 40 GB de VRAM; el adaptador LoRA anade una cantidad marginal. No se dispone de cifras oficiales de cuantizacion para este adaptador.
- GPU recomendadas: H200 (usada en entrenamiento e inferencia), H100 y A100 de 80 GB para BF16.
- Cabe en GPU de consumo: no en BF16; requeriria cuantizacion del base, no documentada para este adaptador.
- Opciones de despliegue: PEFT sobre la base en BF16; el autor proporciona el script `competition/pasal-release/run_entry.py` con los comandos `score`, `generate` y `fit`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el tiempo de generacion registrado suma 0,16 horas de H200 para 1.632 generaciones entre ambos modelos (batch uno, 512 tokens de techo), lo que da un orden de magnitud de decenas de miles de tokens por hora de GPU; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-gpt-oss-20b-Evidence | 20B (base) + LoRA | no disponible | Adaptador legal indonesio con contrato JSON estricto | Apache 2.0 | Hugging Face (repo vacio, 0 descargas) |
| openai/gpt-oss-20b | 20B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA legales genericos | variable | variable | Ajuste de dominio sin benchmark de contrato | variable | variable |

No se dispone de datos publicados de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa con terceros no esta disponible.

## Limitaciones y advertencias

- El propio autor senala que los resultados respaldan una mejora en salida estructurada mas que una mejora amplia en razonamiento juridico: las afirmaciones con citas exactas bajan de 106/120 a 104/120.
- La tasa de abstencion no justificada (89/360) supera el umbral de desarrollo del 5%, por lo que la confirmacion quedo reservada.
- El diagnostico de ortografia (`bantah` frente a `dibantah`) se anadio despues de inspeccionar las salidas, lo que reduce la diferencia de 81 a 11 respuestas; debe interpretarse con cautela.
- Las semillas adicionales se evaluaron sobre preguntas de desarrollo ya expuestas, por lo que miden variabilidad de muestreo, no generalizacion a datos nuevos.
- El adaptador esta limitado al indonesio y al dominio legal indonesio; no se documenta su comportamiento en otros idiomas o jurisdicciones.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar materializados o que el artefacto es meramente referencial; verificar antes de usarlo en produccion.
- Riesgo de alucinacion en citas y veredictos fuera de la distribucion de entrenamiento; requiere validacion humana en contextos legales de alta responsabilidad.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base y de los datos de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-gpt-oss-20b-Evidence
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento upstream: https://huggingface.co/datasets/ilhamfp/Pasal-Evidence-Tool-Training-ID
- Repositorio Halo: https://github.com/whitecircle/halo
- Fuente del Tribunal Supremo: https://putusan3.mahkamahagung.go.id/direktori/download_file/11f0fddfcbdf88749a8d323033303038/zip/11f0fddfcbdcadfcb4c1323033303038
