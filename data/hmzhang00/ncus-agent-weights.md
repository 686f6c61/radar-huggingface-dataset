# hmzhang00/NCUS-Agent-weights

## Resumen

NCUS-Agent-weights es el paquete oficial de pesos del agente clínico NCUS-Agent, un sistema de inteligencia artificial multimodal orientado al análisis de ecografía craneal neonatal (NCUS, por sus siglas en inglés). Lo publica el usuario hmzhang00 en Hugging Face y el código de referencia está alojado en el repositorio GitHub Je1zzz/NCUS-Agent. El modelo resuelve la tarea de apoyar el diagnóstico y la generación de informes clínicos a partir de exámenes de ecografía craneal en neonatos, combinando detección de lesiones, selección de vistas estándar y un modelo de lenguaje visual (VLM) para la descripción y redacción de informes.

El paquete no es un único modelo monolítico, sino un conjunto de artefactos: un ensamblaje de diagnóstico de 7 modelos con contrato de calibración, un selector de vista estándar y un detector de lesiones y puntos de referencia, un VLM base Qwen3.5-9B con adaptadores LoRA para descripción de vistas y redacción de informes, y fragmentos de guías clínicas bilingües de solo lectura. El repositorio ocupa 23,5 GB y se distribuye en formato PyTorch con pesos safetensors bajo licencia MIT, aunque la model card restringe su uso a investigación.

Su relevancia radica en que aplica un enfoque de agente clínico multi-herramienta a una modalidad médica especializada y de nicho, combinando visión por computador clásica con un VLM de 9B parámetros, lo que permite ejecutar el sistema en infraestructura de gama alta pero relativamente accesible en comparación con modelos médicos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 7 modelos de diagnóstico + detector de lesiones y landmarks + VLM Qwen3.5-9B con adaptadores LoRA |
| Parametros totales | no disponible (el VLM base es de 9B; el resto de componentes no detalla tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona guías clínicas bilingües, sin especificar idiomas) |
| Licencia | MIT (con restricción de uso solo para investigación en la model card) |
| Formato de pesos | PyTorch / safetensors (.pth, .safetensors) |

## Arquitectura y entrenamiento

El sistema combina varios componentes especializados. Por un lado, un ensamblaje de diagnóstico formado por 7 modelos con un contrato de calibración, orientado a la clasificación multi-vista de exámenes de ecografía craneal neonatal. Por otro, un módulo de detección que incluye un selector de vista estándar (`roi.pth`) y un detector de lesiones y puntos de referencia (`standard.pth`). Finalmente, un VLM basado en Qwen3.5-9B con adaptadores LoRA específicos para descripción de vistas y redacción de informes, que actúa como capa de razonamiento y generación de texto clínico. El paquete se completa con fragmentos de guías clínicas bilingües de solo lectura y un manifiesto de rutas relativas (`phase5_specialists.json`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card no aporta detalles sobre el proceso de entrenamiento de los componentes de visión ni de los adaptadores LoRA.

## Capacidades

- Análisis de ecografía craneal neonatal mediante un ensamblaje de 7 modelos de diagnóstico multi-vista.
- Selección automática de vista estándar y detección de lesiones y puntos de referencia anatómicos.
- Descripción de vistas ecográficas mediante un VLM con adaptador LoRA específico.
- Redacción de informes clínicos a partir de las descripciones y hallazgos.
- Integración con guías clínicas bilingües de solo lectura para fundamentar las respuestas.
- Flujo de agente multi-herramienta orquestado mediante el comando `python -m ncus validate`.
- Soporte de modo de ejecución completo (`--mode full`) con validación estática sobre un directorio de examen.

## Casos de uso

- Apoyo al diagnóstico en unidades de cuidados intensivos neonatales: el ensamblaje de 7 modelos clasifica exámenes de ecografía craneal multi-vista y el VLM genera un borrador de informe que el clínico revisa, reduciendo el tiempo de documentación.
- Detección asistida de lesiones: el detector `standard.pth` localiza lesiones y puntos de referencia anatómicos en imágenes de ecografía craneal, sirviendo como segunda opinión para el radiólogo.
- Selección automática de vistas estándar: el selector `roi.pth` identifica la vista estándar entre múltiples capturas, lo que facilita la estandarización de protocolos de imagen en estudios neonatales.
- Generación de informes clínicos estructurados: los adaptadores LoRA de redacción de informes producen borradores a partir de las descripciones de vista, integrando fragmentos de guías clínicas bilingües para fundamentar las conclusiones.
- Investigación en IA médica: el paquete permite reproducir el pipeline completo del agente NCUS-Agent sobre conjuntos de exámenes propios, validando el contrato de calibración del ensamblaje.
- Formación y docencia: el sistema puede usarse en entornos académicos para ilustrar cómo un agente multi-herramienta combina visión por computador y un VLM en un dominio clínico especializado.
- Validación de pipelines clínicos: el comando `validate` con modo completo permite verificar la coherencia de un examen antes de su procesamiento definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 23,5 GB, por lo que se requiere espacio en disco equivalente más margen para el entorno de ejecución.
- El VLM base Qwen3.5-9B requiere VRAM significativa; con cuantización en FP16 se estima un mínimo de 18-20 GB de VRAM solo para el VLM, sin contar el ensamblaje de diagnóstico y los detectores.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de gama alta con al menos 24 GB (RTX 4090) para ejecución parcial; el pipeline completo probablemente requiera más de 24 GB.
- No se dispone de datos sobre si cabe en GPU de consumo con cuantización, ni de opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El NCUS-Agent-weights es un paquete especializado en ecografía craneal neonatal con un VLM de 9B parámetros; no se han identificado alternativas directas en la documentación disponible.

## Limitaciones y advertencias

- Uso restringido a investigación: la model card indica explícitamente "Research use only", lo que limita su uso en producción clínica aunque la licencia sea MIT.
- Riesgo de alucinación inherente al componente VLM (Qwen3.5-9B con LoRA), especialmente en la redacción de informes clínicos.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos demográficos o de adquisición de imagen.
- Limitaciones de idioma: no se especifican los idiomas soportados; solo se mencionan guías clínicas bilingües sin detallar cuáles.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para exámenes con muchas vistas o informes extensos.
- El sistema no sustituye el juicio clínico; cualquier salida debe ser revisada por personal médico cualificado.
- No se documentan procesos de calibración clínica ni validación externa en la información disponible.
- El tamaño del repositorio (23,5 GB) y la ausencia de cuantizaciones publicadas complican su despliegue en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hmzhang00/NCUS-Agent-weights
- Repositorio GitHub: https://github.com/Je1zzz/NCUS-Agent
