# Alirezaaaajafaryyy/persian-rtl-fix

## Resumen

`persian-rtl-fix` no es un modelo de inteligencia artificial, sino un *userscript* para Tampermonkey publicado en Hugging Face por el usuario Alirezaaaajafaryyy. Su proposito, segun la propia model card, es corregir la direccion de texto (RTL) en contenido en persa, un problema habitual cuando navegadores y sitios web renderizan texto arabe o persa con direccion de izquierda a derecha. El repositorio se distribuye bajo licencia MIT y no contiene pesos, tokenizador ni configuracion de modelo.

La ficha se redacta siguiendo la estructura solicitada, pero conviene advertir de entrada que la mayor parte de los campos tecnicos propios de un modelo (arquitectura, parametros, contexto, cuantizacion, benchmarks) no son aplicables ni estan disponibles. El unico artefacto identificable es el archivo `persian-rtl-fix.user.js`, que se instala abriendo su enlace *raw* en el navegador con la extension Tampermonkey activa.

Su relevancia es limitada y de nicho: resulta util para usuarios que leen o escriben persa en la web y encuentran bloques de texto con alineacion o direccion incorrectas, pero no ofrece ninguna capacidad de generacion, razonamiento ni procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un userscript JavaScript) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el proposito declarado es corregir RTL para persa) |
| Licencia | MIT |
| Formato de pesos | no disponible (artefacto distribuido como `.user.js`) |

## Arquitectura y entrenamiento

No procede. El repositorio no contiene un modelo entrenado: se trata de codigo JavaScript ejecutado en el navegador del usuario mediante la extension Tampermonkey. No hay datos de entrenamiento, tokens procesados, fases de RLHF/DPO ni innovaciones de inferencia que describir.

La unica informacion tecnica presente en la model card es la etiqueta `userscript` y la instruccion de instalacion: abrir el enlace *raw* de `persian-rtl-fix.user.js`. No se documenta que reglas CSS o manipulaciones del DOM aplica el script, ni en que dominios o selectores actua.

## Capacidades

- Correccion de direccion de texto (RTL) para contenido en persa en paginas web, segun la descripcion del autor.
- Ejecucion en el navegador del cliente mediante Tampermonkey; no requiere servidor ni GPU.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta *tool calling*, function calling ni agentes.
- No tiene capacidades multilingues declaradas; el foco es el persa.
- No hay modo *thinking*, audio ni otras capacidades especiales.
- No se documenta compatibilidad con navegadores concretos ni con sitios especificos.

## Casos de uso

- Lectura de prensa o blogs en persa: el script puede forzar la direccion RTL en parrafos que el sitio renderiza en LTR, mejorando la legibilidad sin modificar el servidor.
- Revision de documentacion tecnica en persa dentro de plataformas que no gestionan bien la bidireccionalidad (por ejemplo, wikis o foros con CSS deficiente).
- Uso en entornos educativos: alumnos que consultan materiales en persa en portales con plantillas LTR pueden aplicar la correccion de forma local.
- Soporte a equipos de localizacion: comprobar como se ve el texto persa en un sitio antes de corregir la hoja de estilos de produccion.
- Accesibilidad personal: usuarios con dificultades de lectura que necesitan alineacion RTL coherente en todas las paginas que visitan.
- Prototipado rapido de reglas RTL: el codigo del userscript puede servir como base para portar las correcciones a CSS del propio sitio.

En todos los casos se trata de una utilidad de navegador, no de un componente de IA; no debe integrarse en pipelines de generacion de texto ni en servicios backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no existen metricas como MMLU, HumanEval o GSM8K aplicables. Tampoco se documentan metricas de rendimiento del script (tiempo de ejecucion, impacto en el DOM o consumo de memoria).

## Requisitos de hardware

- VRAM: no aplica; el script se ejecuta en el navegador del cliente.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo con navegador moderno y la extension Tampermonkey instalada.
- Opciones de despliegue: instalacion manual del archivo `.user.js` mediante el enlace *raw* del repositorio en Tampermonkey; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI porque no existe un modelo que servir.
- Latencia y throughput: no disponibles; dependen del coste de las manipulaciones del DOM que realice el script, no documentadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada alternativas comparables (otros userscripts RTL o extensiones de navegador) ni modelos de IA equivalentes, ya que la categoria del artefacto es distinta.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni procesa lenguaje; cualquier expectativa en ese sentido es incorrecta.
- La model card es minima (dos lineas) y no documenta que hace exactamente el script, que selectores modifica ni en que dominios se activa.
- No se especifican los sitios web compatibles ni los navegadores soportados; el comportamiento en paginas concretas es desconocido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento ni de comunidad.
- Riesgo de seguridad: instalar userscripts de autores desconocidos implica ejecutar codigo arbitrario en el navegador; conviene revisar el codigo antes de instalarlo.
- La licencia MIT permite uso comercial y modificacion, pero no hay garantias ni soporte asociados.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Alirezaaaajafaryyy/persian-rtl-fix
- Archivo del userscript (enlace raw, segun la model card): https://huggingface.co/Alirezaaaajafaryyy/persian-rtl-fix/raw/main/persian-rtl-fix.user.js
- Tampermonkey (extension necesaria para la instalacion): no disponible en la informacion proporcionada.
