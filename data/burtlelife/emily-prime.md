# BurtleLife/emily-prime

## Resumen

Emily es un modelo de lenguaje de nivel de carácter extremadamente pequeno (aproximadamente 127.000 parámetros, cuantizado a 4 bits) publicado por BurtleLife bajo licencia MIT. Su particularidad es que sus pesos están codificados dentro de un número primo probable de 148.169 dígitos, definido como `(payload.gz as an integer) * 2^32 + 189031`. El modelo está entrenado para generar cuentos infantiles cortos y confusos que incluyen el nombre del usuario.

Fue creado el 31 de diciembre de 2026 y su pipeline no está declarado en Hugging Face. El entrenamiento se realizó con aproximadamente 32.000 cuentos infantiles generados por una variante comunitaria de Qwen4-35B-A3B, tras filtrar contenido soez o violento. Su relevancia es fundamentalmente experimental y lúdica: muestra cómo comprimir un modelo mínimo dentro de un primo probable y desplegarlo como un artefacto autocontenido de storyteller de juguete.

Al ser un modelo de 127.000 parámetros y entorno a 4 bits, sus capacidades son muy limitadas: repite frases, confunde pronombres y a veces produce texto incoherente. No está pensado para tareas de producción ni para razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo character-level; no se detalla en la model card) |
| Parametros totales | ~127.000 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible; los pesos se codifican como un entero prime embebido en un numero primo probable de 148.169 digitos (`(payload.gz as an integer) * 2^32 + 189031`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de etiquetarla como "character-level" (nivel de caracter), con aproximadamente 127.000 parametros cuantizados a 4 bits. No se especifica si se trata de un transformer, una red recurrente u otra topologia. Los pesos residen codificados dentro de un numero primo probable de 148.169 digitos que paso pruebas de Fermat con PRST en dos ejecuciones con bases distintas; el autor aclara que es un primo probable, sin prueba formal de primalidad.

El proceso de creacion consistio en generar aproximadamente 32.000 cuentos infantiles diminutos con una variante comunitaria "uncensored heretic" de Qwen4-35B-A3B, filtrar las historias que contenian palabras crudas o violentas y entrenar un modelo de caracteres con el resto. El runner descarta ademas historias que no terminan o que contienen palabras bloqueadas. No se mencionan tecnicas de RLHF, DPO ni datos adicionales de preentrenamiento. La inspiracion del proyecto es `daughter-prime`, de Elijah Croft.

## Capacidades

- Generacion de cuentos infantiles cortos y confusos ("muddled children's stories") que incluyen el nombre del usuario.
- Generacion de texto a nivel de caracter en ingles.
- Narrativa creativa de juguete, sin estructura de razonamiento ni planificacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multilingues declaradas: solo ingles (`en`).
- Sin capacidades de vision, audio ni modo de pensamiento.
- El runner descarta historias incompletas o con palabras bloqueadas, lo que actua como filtro basico de salida.

## Casos de uso

- Prototipos educativos sobre compresion de modelos: permite mostrar como un modelo de 127.000 parametros puede codificarse dentro de un entero primo probable y reconstruirse como storyteller minimo.
- Demostracion ludica en web: el enlace https://crazycool.ca/prime sugiere un despliegue interactivo donde el usuario introduce su nombre y recibe un cuento infantil generado en ingles.
- Pruebas de artefactos autocontenidos: util para validar pipelines de desempaquetado y ejecucion de pesos embebidos en numeros primos, con el chequeo de primalidad como parte del flujo de integracion.
- Ejercicios de investigacion sobre modelos character-level: permite estudiar el comportamiento de redes de ~127.000 parametros entrenadas sobre corpus cortos de cuentos generados sinteticamente.
- Filtrado y curaduria de datos sinteticos: el pipeline de filtrado de palabras crudas/violentas y descarte de historias incompletas sirve como caso practico de academias de datos para modelos diminutos.
- Evaluacion de limites de coherencia: util para medir hasta donde llega un modelo de 4-bit y 127.000 parametros en generacion de texto en ingles, incluyendo repeticiones y confusiones pronominales.
- Pieza de arte generativo: integrar el generador en instalaciones o sitios donde el cuento personalizado funciona como experiencia narrativa de bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida, entorno a pocos kilobytes a decenas de kilobytes para 127.000 parametros a 4 bits; no se proporciona medicion oficial.
- GPU recomendadas: no disponible; por tamano, cualquier CPU o GPU moderna es suficiente para inferencia.
- Cabe en GPU de consumo: si, en cualquiera (incluidas iGPU y Raspberry Pi), dada la magnitud de parametros.
- Opciones de despliegue: el proyecto referencia el runner web https://crazycool.ca/prime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BurtleLife/emily-prime | ~127.000 (4-bit) | No disponible | MIT | Hugging Face (0 descargas, 0 likes) | Character-level, storyteller en ingles |
| daughter-prime (Elijah Croft) | No disponible | No disponible | No disponible | GitHub | Inspiracion conceptual del proyecto |
| Qwen4-35B-A3B (variante comunitaria) | ~35B totales (MoE A3B) | No disponible | No disponible | Comunidad | Modelo generador usado para crear el corpus de entrenamiento |

No hay modelos comparables publicados con el mismo formato de pesos codificados en un primo probable; la comparativa se limita a la inspiracion conceptual y al modelo generador del corpus.

## Limitaciones y advertencias

- Repeticiones frecuentes y confusiones de pronombres, segun reconoce el propio autor.
- Puede producir texto sin sentido.
- El filtro de palabras no es una garantia de seguridad; aunque el runner descarte historias con palabras bloqueadas, no hay auditoria externa.
- Solo soporta ingles (`en`); no se declara soporte para otros idiomas.
- No hay contexto documentado, por lo que la coherencia mas alla de frases cortas no esta garantizada.
- Licencia MIT permite uso comercial y modificaciones; aun asi, la calidad del modelo limita su aplicacion en produccion.
- El numero que contiene los pesos es un primo probable, sin prueba formal de primalidad; no afecta a la inferencia pero conviene tenerlo en cuenta en verificaciones.
- No se documentan procesos de alineacion (RLHF, DPO) ni evaluaciones de sesgo; no se dispone de informacion sobre sesgos conocidos.
- El corpus de entrenamiento se genero sinteticamente con un modelo de terceros, por lo que puede heredar sesgos de ese generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurtleLife/emily-prime
- Demo web: https://crazycool.ca/prime
- Codigo y numero: https://github.com/Ex8-ca/emily-prime
- Proyecto inspirador: https://github.com/elijahcroft/daughter-prime
