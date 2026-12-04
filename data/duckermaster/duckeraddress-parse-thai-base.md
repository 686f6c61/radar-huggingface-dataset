# DuckerMaster/DuckerAddress-Parse-Thai-Base

## Resumen

DuckerAddress-Parse-Thai-Base es un modelo de extraccion de componentes de direcciones postales en tailandes, desarrollado por DuckerMaster. No es una red neuronal: es un pipeline hibrido en cascada de cinco etapas (sanitizador, regex, trie geografico GeoThai, CRF de cadena lineal implementado con python-crfsuite y normalizador) que convierte texto libre de direcciones en diez campos canonicos listos para base de datos. Su objetivo es el parseo de alta velocidad en CPU para sistemas de logistica y envio.

El modelo ocupa 0,52 MB en disco (fichero `address_crf.crfsuite`) y funciona en un solo hilo de CPU x86_64 sin GPU ni CUDA, con una latencia media declarada de 2,41 ms por muestra (p95 de 3,88 ms). Se publica bajo licencia MIT y esta pensado como prototipo de investigacion acompanante del dataset DuckerMaster/Thai-Unstructured-Address-Parsing.

Es relevante porque ataca un problema muy concreto del mercado tailandes (direcciones no estructuradas, con abreviaturas y ruido) con un coste computacional minimo, aunque sus metricas proceden exclusivamente de datos sinteticos y el propio autor advierte de un 80 % de falsos positivos si se le alimenta con chat sin filtrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido en cascada de 5 etapas: sanitizador + regex + trie geografico GeoThai + CRF de cadena lineal (python-crfsuite) + normalizador |
| Parametros totales | no disponible (modelo CRF basado en caracteristicas, no una red neuronal con pesos densos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa la cadena de entrada completa; sin ventana declarada) |
| Tipos de cuantizacion | no aplica (no hay pesos en coma flotante; el modelo es un fichero CRF de 0,52 MB) |
| Idiomas soportados | tailandes (th) |
| Licencia | MIT |
| Formato de pesos | `address_crfsuite.crfsuite` (serializacion nativa de python-crfsuite); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema es una cascada secuencial, no un transformer. La primera etapa sanitiza el texto de entrada; la segunda aplica expresiones regulares para patrones estructurados (numeros de casa, codigos postales, telefonos); la tercera consulta un trie con el lexico geografico administrativo tailandes (GeoThai); la cuarta es un CRF de cadena lineal entrenado con python-crfsuite que etiqueta los tokens restantes; y la quinta normaliza la salida a diez componentes canonicos (recipient, house_no, village_no, lane_or_alley, road, subdistrict, district, province, postal_code, phone_number) y devuelve ademas los spans de caracteres exactos.

El entrenamiento se realizo sobre el dataset sintetico DuckerMaster/Thai-Unstructured-Address-Parsing, con 12.280 muestras generadas por reglas y plantillas. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del corpus ni si hubo ajuste por RLHF o DPO (no aplicable a un CRF). La innovacion tecnica principal es la combinacion de un lexico geografico en trie con un CRF para manejar variabilidad de plantillas, y la garantia de fuga cero de telefonos hacia campos que no son de telefono (0,00 % sobre 1.280 muestras de prueba).

## Capacidades

- Extraccion de componentes de direcciones postales tailandesas en diez campos canonicos normalizados.
- Devolucion de spans de caracteres exactos (inicio y fin) para resaltado en interfaces.
- Manejo de texto no estructurado con abreviaturas, ruido y plantillas no vistas.
- Deteccion y normalizacion de numeros de telefono (formato canonico sin guiones).
- Ejecucion en CPU de un solo hilo, sin GPU ni dependencias CUDA.
- Alta velocidad: latencia media de 2,41 ms y p99 de 4,37 ms por muestra.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No tiene capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al tailandes; no se declaran otros idiomas.

## Casos de uso

- Normalizacion de direcciones en sistemas de logistica: el pipeline convierte texto libre de etiquetas de envio en campos estructurados (provincia, distrito, subdistrito, codigo postal) listos para insertar en una base de datos relacional, con latencia inferior a 5 ms por registro.
- Geocodificacion previa: los componentes normalizados (subdistrict, district, province) alimentan un geocodificador o un servicio de mapas para obtener coordenadas, aprovechando el trie GeoThai para resolver nombres administrativos.
- Validacion de formularios de checkout: al recibir una direccion introducida por el usuario, el modelo extrae y normaliza los campos, permitiendo comparar con el formato esperado y marcar componentes ausentes o mal formados.
- Enriquecimiento de pedidos en e-commerce: procesamiento por lotes de direcciones historicas no estructuradas para poblar campos estructurados y habilitar analitica por region.
- Deteccion y enmascaramiento de telefonos: la garantia de fuga cero de telefonos hacia otros campos permite separar el numero de telefono del resto de la direccion para cumplimiento de privacidad.
- Resaltado en interfaces de operador: los spans exactos de caracteres permiten subrayar en pantalla cada componente reconocido dentro del texto original, util en herramientas de atencion al cliente o back-office.
- Preprocesado para modelos mayores: usar la salida normalizada como entrada limpia para un LLM o un sistema de reglas aguas abajo, reduciendo coste y variabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits sinteticos del dataset DuckerMaster/Thai-Unstructured-Address-Parsing:

| Split | Muestras | Descripcion | Strict Macro-F1 (IC 95 %) | Exact Match direccion completa (IC 95 %) | Fuga de telefono |
|---|---|---|---|---|---|
| Test 3A | 600 | 100 plantillas no vistas, lexico visto | 0,9626 [0,9552; 0,9696] | 81,33 % [78,02 %; 84,25 %] | 0,00 % (0/600) |
| Test 3B | 600 | 20 % de lexico administrativo no visto (OOV) | 0,9046 [0,8936; 0,9156] | 55,00 % [51,00 %; 58,94 %] | 0,00 % (0/600) |
| Test 3C | 80 | Estres y ruido de chat negativo | no disponible (F1 indefinido, TP=0) | 20,00 % [12,70 %; 30,05 %] | 0,00 % (0/80) |

Rendimiento de latencia declarado (50 calentamientos, 400 iteraciones): media 2,41 ms, mediana 2,24 ms, p95 3,88 ms, p99 4,37 ms por muestra.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU (huella de memoria declarada inferior o igual a 85 MB).
- GPU: no requiere GPU; funciona en cualquier CPU x86_64 de proposito general de un solo hilo.
- Cabe en cualquier maquina consumer, incluidos portatiles de bajos recursos y entornos contenedorizados sin acelerador.
- Despliegue: paquete Python con python-crfsuite y rapidfuzz (ruedas binarias precompiladas); no compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan pesos de red neuronal.
- Latencia estimada segun el autor: 2,41 ms de media y 4,37 ms en p99 por muestra; throughput muy alto al no haber GPU ni paralelismo necesario.
- Dependencias nativas: python-crfsuite y rapidfuzz.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los parsers de direcciones tailandeses basados en transformers (por ejemplo, variantes de WangchanBERTa ajustadas para NER) no aparecen documentados en esta ficha, por lo que no se ofrece tabla comparativa con cifras.

| Criterio | DuckerAddress-Parse-Thai-Base | Alternativas basadas en transformers |
|---|---|---|
| Parametros | no disponible (CRF de 0,52 MB) | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | F1 0,9626 en Test 3A sintetico | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | Hugging Face + GitHub | no disponible |

## Limitaciones y advertencias

- Todos los benchmarks proceden exclusivamente de datos sinteticos (12.280 muestras generadas por reglas y plantillas); no se ha evaluado sobre datos reales de produccion.
- El rendimiento en texto real desordenado, dialectos no estandarizados o jerga fuera del lexico puede ser inferior al declarado.
- Tasa de falsos positivos del 80,0 % (64/80) en Test 3C con ruido y chat: el modelo une agresivamente patrones numericos (marcas de tiempo, precios) a campos de direccion. Nunca debe alimentarse con mensajes de chat sin un filtro de intencion previo.
- El modelo es un parser de componentes, no un clasificador de intencion de direccion.
- Cobertura limitada al idioma tailandes; no soporta otros idiomas.
- Dependencia del lexico geografico GeoThai: un 20 % de lexico administrativo no visto reduce el Exact Match del 81,33 % al 55,00 %.
- Licencia MIT: permite uso comercial, pero el autor lo describe como prototipo de investigacion y no ofrece garantias de calidad en produccion.
- Sin capacidad de generar texto, razonar ni invocar herramientas; no sustituye a un LLM en tareas generales.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuckerMaster/DuckerAddress-Parse-Thai-Base
- Dataset: https://huggingface.co/datasets/DuckerMaster/Thai-Unstructured-Address-Parsing
- Repositorio GitHub: https://github.com/PlamGG/Thai-Address-Component-Parser
- Imagen de accuracy frente a latencia: https://huggingface.co/DuckerMaster/DuckerAddress-Parse-Thai-Base/resolve/main/assets/m1_accuracy_vs_latency_pilot.png
- Imagen de matriz de ablacion: https://huggingface.co/DuckerMaster/DuckerAddress-Parse-Thai-Base/resolve/main/assets/m2_ablation_matrix.png
