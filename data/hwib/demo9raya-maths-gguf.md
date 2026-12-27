# HWIB/Demo9raya-Maths-GGUF

## Resumen

Demo9raya-Maths-GGUF es una distribucion cuantizada en formato GGUF de MiniCPM5-2B, el modelo base de 2.516.756.480 parametros desarrollado por OpenBMB. El autor identificado como HWIB publica esta version orientada a la ayuda con ejercicios de matematicas de segundo ano de bachillerato del sistema marroqui, en frances y con ejecucion prevista en telefono sin conexion.

El modelo no ha sido reentrenado: la unica modificacion respecto al MiniCPM5-2B original es una consigna de profesor de matematicas inscrita por defecto en el modelo de conversacion del archivo GGUF. Se distribuye bajo licencia Apache 2.0 y declara compatibilidad con endpoints. El proyecto no esta afiliado a OpenBMB.

Su relevancia es limitada y experimental: el propio autor lo describe como una version de test destinada a adultos y docentes, no a estudiantes sin supervision. Cuenta con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 4,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Frances (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniCPM5-2B (tipo de transformer, cabezas de atencion, mecanismos de atencion o datos de entrenamiento). Lo unico documentado es el origen: se trata del modelo MiniCPM5-2B de OpenBMB con licencia Apache 2.0, distribuido como pesos cuantizados en GGUF.

El proceso de adaptacion documentado consiste exclusivamente en la insercion de une consigna de sistema con rol de profesor de matematicas en la plantilla de conversacion del archivo GGUF. No se mencionan etapas de ajuste fino, RLHF, DPO ni reentrenamiento de ningun tipo, ni datos adicionales sobre volumen de tokens o composicion del corpus original.

## Capacidades

- Generacion de texto conversacional en frances, orientada a la resolucion asistida de ejercicios de matematicas.
- Interpretacion de enunciados de ejercicios de matematicas de nivel de bachillerato marroqui (segundo ano).
- Funcionamiento sin conexion en telefono mediante cuantizacion GGUF.
- Consigna de sistema integrada por defecto en la plantilla de conversacion, que orienta el comportamiento al rol de docente de matematicas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues no documentadas mas alla del frances declarado en los metadatos.

## Casos de uso

- Apoyo al profesorado en la preparacion de ejercicios: el modelo puede generar variantes de problemas de nivel de bachillerato en frances, revisar enunciados y proponer correcciones preliminares antes de la validacion docente.
- Asistencia a tutores y adultos en la explicacion de procedimientos matematicos: dado que el autor restringe el uso a adultos y docentes, encaja en sesiones de estudio guiadas donde el adulto supervisa cada respuesta.
- Despliegue en telefono sin cobertura en zonas rurales: los archivos Q4_K_M y Q8_0 permiten ejecucion local en dispositivos de 4 y 6 GB de memoria respectivamente, sin depender de conectividad.
- Prototipado de asistentes educativos en frances: la licencia Apache 2.0 permite integrar los pesos en pruebas de concepto y demostraciones de bajo coste.
- Generacion de explicaciones paso a paso como borrador: el modelo puede producir borradores de resolucion que el docente verifica y adapta al temario oficial.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece dos niveles de cuantizacion (Q4_K_M y Q8_0) utiles para medir el compromiso entre calidad de respuesta matematica y huella de memoria en movilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: entorno a 2,5-3 GB de pesos efectivos, apto para telefonos con 6 GB de memoria segun la model card.
- VRAM estimada para Q4_K_M: sensiblemente inferior, apto para telefonos con 4 GB de memoria segun la model card.
- GPU de escritorio: no se especifican recomendaciones; con 2.516.756.480 parametros cualquier GPU con al menos 4 GB de VRAM puede alojar la cuantizacion Q4_K_M.
- GPU de consumo: cabe en tarjetas consumer de gama media y alta (RTX 3060 en adelante) incluso con Q8_0.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la model card declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HWIB/Demo9raya-Maths-GGUF | 2.516.756.480 | no disponible | Apache 2.0 | GGUF, repositorio con 0 descargas |
| openbmb/MiniCPM5-2B | 2.516.756.480 (modelo base) | no disponible | Apache 2.0 | pesos originales del modelo base |
| Qwen2.5-1.5B / Qwen2.5-3B | 1.500.000.000 / 3.000.000.000 | no disponible en esta ficha | Apache 2.0 / otras segun variante | amplia disponibilidad en GGUF |
| Gemma 2 2B | 2.600.000.000 | no disponible en esta ficha | Gemma Terms | disponible en GGUF con condiciones propias |

La comparativa se basa unicamente en datos de metadatos; no hay resultados de benchmarks publicados para Demo9raya que permitan contrastar calidad frente a MiniCPM5-2B o a los alternativas listadas.

## Limitaciones y advertencias

- Version de test declarada por el autor: destinada a adultos y docentes, con indicacion expresa de no dejar el modelo a un alumno en solitario.
- Riesgo de error matematico: la propia model card advierte de que el modelo puede equivocarse y emplear metodos fuera del programa oficial; exige verificacion de cada respuesta.
- Sesgos no documentados: no se aporta informacion sobre sesgos del modelo base ni sobre su comportamiento fuera del enfoque matematico.
- Idioma: solo se declara frances. No hay evidencia de rendimiento fiable en arabe, castellano u otras lenguas, a pesar del contexto educativo marroqui.
- Contexto: no se documenta la longitud de contexto soportada, por lo que no se recomienda para dialogos largos o documentos extensos sin verificacion previa.
- Licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; el proyecto se declara no afiliado a OpenBMB.
- Caveat de produccion: con 0 descargas y 0 likes, la validacion comunitaria es nula; no es un artefacto adecuado para despliegues criticos sin evaluacion propia.
- La consigna de sistema embebida en la plantilla puede alterar o limitar el comportamiento por defecto del modelo base cuando se reutilice fuera del contexto educativo previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HWIB/Demo9raya-Maths-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
